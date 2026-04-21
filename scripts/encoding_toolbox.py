#!/usr/bin/env python3
"""Encoding Toolbox - Base64↔URL↔Hex↔HTML↔Unicode."""
import base64, urllib.parse, sys

class EncodingToolbox:
    def base64_encode(self, text):
        return base64.b64encode(text.encode()).decode()
    def base64_decode(self, text):
        return base64.b64decode(text.encode()).decode()
    def url_encode(self, text):
        return urllib.parse.quote(text)
    def url_decode(self, text):
        return urllib.parse.unquote(text)
    def hex_encode(self, text):
        return text.encode().hex()
    def hex_decode(self, text):
        return bytes.fromhex(text).decode()
    def html_encode(self, text):
        return ''.join(f'&#{ord(c)};' for c in text)
    def html_decode(self, text):
        import html
        return html.unescape(text)
    def unicode_escape(self, text):
        return text.encode('unicode_escape').decode()
    def unicode_unescape(self, text):
        return text.encode().decode('unicode_escape')

def main():
    import json
    text = sys.argv[1] if len(sys.argv) > 1 else "Hello 世界"
    t = EncodingToolbox()
    print(json.dumps({
        'original': text,
        'base64': t.base64_encode(text),
        'url': t.url_encode(text),
        'hex': t.hex_encode(text),
        'html': t.html_encode(text),
        'unicode_escape': t.unicode_escape(text),
    }, ensure_ascii=False, indent=2))

if __name__ == '__main__': main()
