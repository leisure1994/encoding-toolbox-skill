# Encoding Toolbox Skill

Base64↔URL编码↔Hex↔HTML实体↔Unicode转义，一键互转。

## 用法

```python
from scripts.encoding_toolbox import EncodingToolbox
t = EncodingToolbox()
t.base64_encode("Hello")   # → "SGVsbG8="
t.url_encode("a b+c")    # → "a+b%2Bc"
t.hex_encode("Hi")       # → "4869"
```

```bash
python scripts/encoding_toolbox.py "Hello 世界"
```

## 赞助

- 爱发电: https://ifdian.net/a/leisure1994

## License

MIT
