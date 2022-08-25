Common cryptography tasks.  

### Functions  
| Name | Brief |  
| ---- | ----- |  
| [MTY_CRC32](MTY_CRC32) | CRC32 checksum. |  
| [MTY_DJB2](MTY_DJB2) | Daniel J. Bernstein's classic string hash function. |  
| [MTY_BytesToHex](MTY_BytesToHex) | Convert bytes to a hex string. |  
| [MTY_HexToBytes](MTY_HexToBytes) | Convert a hex string to bytes. |  
| [MTY_BytesToBase64](MTY_BytesToBase64) | Convert bytes to a Base64 string. |  
| [MTY_CryptoHash](MTY_CryptoHash) | Run a hash algorithm on a buffer with optional HMAC key. |  
| [MTY_CryptoHashFile](MTY_CryptoHashFile) | Run a hash algorithm on the contents of a file with optional HMAC key. |  
| [MTY_GetRandomBytes](MTY_GetRandomBytes) | Generate cryptographically strong random bytes. |  
| [MTY_GetRandomUInt](MTY_GetRandomUInt) | Generate a random unsigned integer within a range. |  
| [MTY_AESGCMCreate](MTY_AESGCMCreate) | Create an `MTY_AESGCM` context for AES-GCM-128 encryption/decryption. |  
| [MTY_AESGCMDestroy](MTY_AESGCMDestroy) | Destroy an `MTY_AESGCM` context. |  
| [MTY_AESGCMEncrypt](MTY_AESGCMEncrypt) | Encrypt plain text with a nonce using AES-GCM-128 and output the GCM tag. |  
| [MTY_AESGCMDecrypt](MTY_AESGCMDecrypt) | Decrypt cipher text with a nonce and GCM tag using AES-GCM-128. |  
### Enumerations  
| Name | Brief |  
| ---- | ----- |  
| [MTY_Algorithm](MTY_Algorithm) | Hash algorithms. |  
### Literals  
| Name | Value | Details |  
| ---- | ----- | ------- |  
| `MTY_SHA1_SIZE` | `20` | Size in bytes of a SHA-1 digest. |  
| `MTY_SHA1_HEX_MAX` | `48` | Comfortable buffer size for a hex string SHA-1 digest. |  
| `MTY_SHA256_SIZE` | `32` | Size in bytes of a SHA-256 digest. |  
| `MTY_SHA256_HEX_MAX` | `72` | Comfortable buffer size for a hex string SHA-256 digest. |  
