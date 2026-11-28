#!/usr/bin/env python3
"""Slop and usability auditor for delivered HTML/CSS. Version 2.

Usage: python3 audit.py <file-or-folder> [...]

Stdlib only. Per file it checks: WCAG contrast of text/background pairs,
touch target sizes, focus styles, form labels, alt text, viewport rules,
banned generic copy, pictograph emoji in content, gradient and glass
overuse, raw hex values outside the token block, and tiny text.

Contrast pairing model (stylesheet + light DOM pass, no rendering):
a rule's text color is paired with, in order, the background declared in
the same rule, the background of an ancestor selector, the surface the
element actually sits on in the DOM (nearest ancestor-or-self element
whose class or tag declares a background), then the page background.
Gradients are checked against their worst stop. Variables are resolved
through chains of any depth. A score of 100 with 0 pairs checked means
the check did not run; treat that as a failure of the audit, not a pass.

Exit code 0 when no FAIL, 1 when any FAIL. Score starts at 100 per file:
FAIL costs 10, WARN costs 3.
"""
import os
import re
import sys
from html.parser import HTMLParser

BANNED_COPY = [
    "seamless", "elevate your", "unlock the power", "unlock your", "empower",
    "supercharge", "next-level", "next level", "cutting-edge", "cutting edge",
    "revolutionary", "effortless", "welcome to our", "your journey",
    "all-in-one solution", "lorem ipsum", "game-changer", "game changer",
    "world-class", "best-in-class", "leverage our", "synergy",
]
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2728\uFE0F]")
HEX = re.compile(r"#[0-9a-fA-F]{3,8}\b")
VOID = {"img", "input", "meta", "br", "link", "hr", "source", "wbr"}


def srgb(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hexcolor):
    h = hexcolor.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    if len(h) == 8:
        h = h[:6]
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * srgb(r) + 0.7152 * srgb(g) + 0.0722 * srgb(b)


def contrast(fg, bg):
    l1, l2 = luminance(fg), luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


NAMED = {"white": "#ffffff", "black": "#000000"}


def norm_color(v):
    v = (v or "").strip().lower()
    if v in NAMED:
        return NAMED[v]
    m = HEX.search(v)
    return m.group(0) if m else None


def css_rules(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        props = {}
        for decl in body.split(";"):
            if ":" in decl:
                k, v = decl.split(":", 1)
                props[k.strip().lower()] = v.strip()
        for one in sel.split(","):
            yield one.strip(), props


class Page(HTMLParser):
    """Collects form/image/viewport facts plus, for every class and tag,
    the background surface its elements actually sit on."""

    def __init__(self, surface_bgs):
        super().__init__(convert_charrefs=True)
        self.surface_bgs = surface_bgs  # selector-ish key -> [hex, ...]
        self.dom_surface = {}           # class or tag -> [hex, ...]
        self.inputs = []
        self.label_fors = set()
        self.imgs_no_alt = 0
        self.text_chunks = []
        self.viewport = None
        self._label_depth = 0
        self._stack = []                # list of (tag, [classes])

    def _surface_for(self, tag, classes):
        chain = [(tag, classes)] + list(reversed(self._stack))
        for t, cls in chain:
            for c in cls:
                if "." + c in self.surface_bgs:
                    return self.surface_bgs["." + c]
            if t in self.surface_bgs:
                return self.surface_bgs[t]
        return None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = (a.get("class") or "").split()
        surf = self._surface_for(tag, classes)
        if surf:
            for c in classes:
                self.dom_surface.setdefault(c, surf)
            self.dom_surface.setdefault(tag, surf)
        if tag == "label":
            self._label_depth += 1
            if a.get("for"):
                self.label_fors.add(a["for"])
        elif tag == "input":
            self.inputs.append((a, self._label_depth > 0))
        elif tag == "img":
            if "alt" not in a:
                self.imgs_no_alt += 1
        elif tag == "meta" and a.get("name") == "viewport":
            self.viewport = a.get("content", "")
        if tag not in VOID:
            self._stack.append((tag, classes))

    def handle_endtag(self, tag):
        if tag == "label" and self._label_depth > 0:
            self._label_depth -= 1
        for i in range(len(self._stack) - 1, -1, -1):
            if self._stack[i][0] == tag:
                del self._stack[i:]
                break

    def handle_data(self, data):
        if data.strip():
            self.text_chunks.append(data)


def audit_file(path):
    with open(path, encoding="utf-8", errors="ignore") as f:
        html = f.read()
    findings = []

    def fail(msg):
        findings.append(("FAIL", msg))

    def warn(msg):
        findings.append(("WARN", msg))

    styles = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", html, flags=re.S | re.I))
    inline = " ".join(re.findall(r'style="([^"]*)"', html))
    rules = list(css_rules(styles))

    root_vars = {}
    for sel, props in rules:
        if ":root" in sel:
            for k, v in props.items():
                if k.startswith("--"):
                    root_vars[k] = v

    def resolve(v, depth=0):
        if not v or depth > 8:
            return v
        m = re.search(r"var\(\s*(--[\w-]+)\s*(?:,[^)]*)?\)", v)
        if m and m.group(1) in root_vars:
            return resolve(v[: m.start()] + root_vars[m.group(1)] + v[m.end():], depth + 1)
        return v

    def bg_of(props):
        raw = props.get("background-color", "") or props.get("background", "")
        raw = resolve(raw)
        if "transparent" in raw and not HEX.search(raw):
            return []
        cols = [norm_color(c) for c in HEX.findall(raw)]
        cols = [c for c in cols if c]
        if not cols:
            c = norm_color(raw)
            return [c] if c else []
        return cols

    bg_by_selector = {}
    for sel, props in rules:
        bgs = bg_of(props)
        if bgs:
            bg_by_selector[sel] = bgs

    page = Page(bg_by_selector)
    try:
        page.feed(html)
    except Exception:
        pass

    def ancestor_bgs(sel):
        parts = re.split(r"\s*[>+~]\s*|\s+", sel.strip())
        for i in range(len(parts) - 1, 0, -1):
            cand = " ".join(parts[:i])
            if cand in bg_by_selector:
                return bg_by_selector[cand]
        return None

    def dom_bgs(sel):
        # Only class-bearing selectors get a DOM surface: a bare tag rule
        # (a, p, th) applies on many surfaces, so pairing it with the one
        # surface its first element happened to sit on invents failures.
        classes = re.findall(r"\.([\w-]+)", sel)
        for c in reversed(classes):
            if c in page.dom_surface:
                return page.dom_surface[c]
        return None

    # ---- contrast ----
    page_bg = "#ffffff"
    for sel, props in rules:
        if sel in ("body", "html") or sel.startswith("body"):
            bgs = bg_of(props)
            if bgs:
                page_bg = bgs[0]
    checked_pairs = 0
    for sel, props in rules:
        fg = norm_color(resolve(props.get("color", "")))
        if not fg:
            continue
        bgs = bg_of(props) or ancestor_bgs(sel) or dom_bgs(sel) or [page_bg]
        bg_show = min(bgs, key=lambda b: contrast(fg, b))
        ratio = contrast(fg, bg_show)
        checked_pairs += 1
        m = re.match(r"([\d.]+)px", props.get("font-size", ""))
        large = m and float(m.group(1)) >= 24
        need = 3.0 if large else 4.5
        if ratio < need:
            fail(f"contrast {ratio:.2f}:1 for '{sel}' text {fg} on {bg_show} (needs {need}:1)")
    if rules and checked_pairs == 0:
        fail("auditor checked 0 contrast pairs; the contrast check did not run")

    # ---- focus styles ----
    if not re.search(r":focus", styles):
        fail("no :focus style anywhere; keyboard users get no visible focus")

    # ---- touch targets ----
    for sel, props in rules:
        if re.search(r"(button|\.btn|a\.|input|select)", sel):
            for prop in ("height", "min-height"):
                m = re.match(r"([\d.]+)px", props.get(prop, ""))
                if m and float(m.group(1)) < 44:
                    fail(f"target '{sel}' sets {prop}: {m.group(1)}px (under 44px)")
            m = re.match(r"([\d.]+)px", props.get("font-size", ""))
            if m and float(m.group(1)) < 12:
                warn(f"'{sel}' font-size {m.group(1)}px is very small")

    # ---- forms ----
    for attrs, wrapped in page.inputs:
        itype = attrs.get("type", "text")
        if itype in ("hidden", "submit", "button"):
            continue
        labelled = (
            wrapped
            or (attrs.get("id") and attrs["id"] in page.label_fors)
            or attrs.get("aria-label")
            or attrs.get("aria-labelledby")
        )
        if not labelled:
            if attrs.get("placeholder"):
                fail(f"input '{attrs.get('name', itype)}' uses placeholder as its only label")
            else:
                fail(f"input '{attrs.get('name', itype)}' has no label")

    # ---- images ----
    if page.imgs_no_alt:
        fail(f"{page.imgs_no_alt} image(s) missing alt attribute")

    # ---- viewport ----
    if path.endswith((".html", ".htm")):
        if page.viewport is None:
            warn("no viewport meta tag")
        elif "user-scalable=no" in page.viewport or "maximum-scale" in page.viewport:
            fail("viewport disables zoom")

    # ---- copy ----
    text = " ".join(page.text_chunks).lower()
    for phrase in BANNED_COPY:
        if phrase in text:
            fail(f"banned generic copy found: '{phrase}'")

    # ---- emoji ----
    emojis = EMOJI.findall(" ".join(page.text_chunks))
    if emojis:
        warn(f"{len(emojis)} pictograph emoji in content; icons must be SVG, text must not lean on emoji")

    # ---- gradients and glass ----
    grads = len(re.findall(r"linear-gradient|radial-gradient", styles + inline))
    purple_grad = re.search(
        r"gradient\([^)]*(#7c3aed|#8b5cf6|#a855f7|#6366f1|#667eea|#764ba2|purple|violet|indigo)",
        (styles + inline).lower(),
    )
    if purple_grad:
        warn("purple/indigo gradient detected: the most common AI default; needs a world-anchor reason")
    if grads > 3:
        fail(f"{grads} gradients in CSS; decoration is doing the design's job")
    elif grads >= 2:
        warn(f"{grads} gradients in CSS")
    glass = len(re.findall(r"backdrop-filter", styles + inline))
    if glass > 2:
        fail(f"backdrop-filter used {glass} times; glass everywhere is a default, not a system")
    elif glass == 2:
        warn("backdrop-filter used twice")

    # ---- raw hex outside token block ----
    raw = 0
    for sel, props in rules:
        if ":root" in sel:
            continue
        for v in props.values():
            if "var(" not in v:
                raw += len(HEX.findall(v))
    raw += len(HEX.findall(inline))
    if raw > 6:
        warn(f"{raw} raw hex values outside the token block; components should use semantic tokens")

    # ---- centered everything ----
    centers = len(re.findall(r"text-align\s*:\s*center", styles))
    if centers >= 4:
        warn(f"text-align:center in {centers} rules; centered-everything is a layout default")

    score = 100 - 10 * sum(1 for lv, _ in findings if lv == "FAIL") - 3 * sum(1 for lv, _ in findings if lv == "WARN")
    return findings, max(score, 0), checked_pairs


def main():
    paths = []
    for arg in sys.argv[1:]:
        if os.path.isdir(arg):
            for root, _, files in os.walk(arg):
                paths += [os.path.join(root, f) for f in files if f.endswith((".html", ".htm", ".css"))]
        else:
            paths.append(arg)
    if not paths:
        print("usage: audit.py <file-or-folder>")
        sys.exit(2)
    any_fail = False
    for p in sorted(paths):
        if p.endswith(".css"):
            import tempfile
            with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as t:
                t.write(f"<style>{open(p, encoding='utf-8', errors='ignore').read()}</style>")
                tname = t.name
            findings, score, pairs = audit_file(tname)
            os.unlink(tname)
        else:
            findings, score, pairs = audit_file(p)
        print(f"\n== {p} :: score {score}/100 :: {pairs} contrast pair(s) checked")
        for lv, msg in findings:
            print(f"  [{lv}] {msg}")
            if lv == "FAIL":
                any_fail = True
        if not findings:
            print("  clean")
    sys.exit(1 if any_fail else 0)


if __name__ == "__main__":
    main()
