# EncodingUtil (`C_EncodingUtil`)

- **Retail** (12.1.7, build 71401, interface 120107): ✅ yes
- **Forever** (1.60.1, build 71346, interface 16001): ✅ yes, identical to Retail

Marks: ✅ available, ❌ not available, ⚠️ exists but the signature or payload differs.

## Functions

| Function | Returns | Retail | Forever | Flags |
|---|---|---|---|---|
| `C_EncodingUtil.CompressString(source, method, level)` | output | ✅ | ✅ |  |
| `C_EncodingUtil.DecodeBase64(source, variant)` | output | ✅ | ✅ |  |
| `C_EncodingUtil.DecodeHex(source)` | output | ✅ | ✅ |  |
| `C_EncodingUtil.DecompressString(source, method)` | output | ✅ | ✅ |  |
| `C_EncodingUtil.DeserializeCBOR(source)` | value | ✅ | ✅ |  |
| `C_EncodingUtil.DeserializeJSON(source)` | value | ✅ | ✅ |  |
| `C_EncodingUtil.EncodeBase64(source, variant)` | output | ✅ | ✅ |  |
| `C_EncodingUtil.EncodeHex(source)` | output | ✅ | ✅ |  |
| `C_EncodingUtil.SerializeCBOR([value], [options])` | output | ✅ | ✅ |  |
| `C_EncodingUtil.SerializeJSON([value], [options])` | output | ✅ | ✅ |  |

### Signatures

#### C_EncodingUtil.CompressString
```lua
C_EncodingUtil.CompressString(source: stringView, method: CompressionMethod, level: CompressionLevel) -> output: string
```
Flags: secret args only when untainted

#### C_EncodingUtil.DecodeBase64
```lua
C_EncodingUtil.DecodeBase64(source: stringView, variant: Base64Variant) -> output: string
```
Flags: secret args only when untainted

#### C_EncodingUtil.DecodeHex
```lua
C_EncodingUtil.DecodeHex(source: string) -> output: string
```
Flags: secret args only when untainted

#### C_EncodingUtil.DecompressString
```lua
C_EncodingUtil.DecompressString(source: stringView, method: CompressionMethod) -> output: string
```
Flags: secret args only when untainted

#### C_EncodingUtil.DeserializeCBOR
```lua
C_EncodingUtil.DeserializeCBOR(source: stringView) -> value: LuaValueVariant?
```
Flags: secret args only when untainted

#### C_EncodingUtil.DeserializeJSON
```lua
C_EncodingUtil.DeserializeJSON(source: string) -> value: LuaValueVariant?
```
Flags: secret args only when untainted

#### C_EncodingUtil.EncodeBase64
```lua
C_EncodingUtil.EncodeBase64(source: stringView, variant: Base64Variant) -> output: string
```
Flags: secret args only when untainted

#### C_EncodingUtil.EncodeHex
```lua
C_EncodingUtil.EncodeHex(source: stringView) -> output: string
```
Flags: secret args only when untainted

#### C_EncodingUtil.SerializeCBOR
```lua
C_EncodingUtil.SerializeCBOR(value: LuaValueVariant?, options: CBORSerializationOptions?) -> output: string
```
Flags: secret args only when untainted

#### C_EncodingUtil.SerializeJSON
```lua
C_EncodingUtil.SerializeJSON(value: LuaValueVariant?, options: JSONSerializationOptions?) -> output: string
```
Flags: secret args only when untainted

## Tables (enums and structures)

### Base64Variant (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Standard` | Base64Variant | = 0; Encodes with the alphabet defined in RFC 4648 (with potential padding bytes) |
| `StandardUrlSafe` | Base64Variant | = 1; Encodes with the 'URL and Filename Safe' alphabet from RFC 4648 (with potential padding bytes) |

### CBORSerializationOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `ignoreSerializationErrors` | bool | default False; If true, attempt to ignore errors from unsupported values and instead replace them where applicable with 'undefined' CBOR items. |

### CompressionLevel (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Default` | CompressionLevel | = 0 |
| `OptimizeForSpeed` | CompressionLevel | = 1 |
| `OptimizeForSize` | CompressionLevel | = 2 |

### CompressionMethod (Enumeration)
| Field | Type | Notes |
|---|---|---|
| `Deflate` | CompressionMethod | = 0 |
| `Zlib` | CompressionMethod | = 1 |
| `Gzip` | CompressionMethod | = 2 |

### JSONSerializationOptions (Structure)
| Field | Type | Notes |
|---|---|---|
| `ignoreSerializationErrors` | bool | default False; If true, attempt to ignore errors from unsupported values and instead replace them where applicable with 'null' JSON values. |

