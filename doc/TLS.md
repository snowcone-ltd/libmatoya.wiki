TLS/DTLS protocol wrapper.  

This module performs no IO and acts as a TLS engine that requires you to feed it input and in turn will output data suitable for sending over a network.  

### Functions  
| Name | Brief |  
| ---- | ----- |  
| [MTY_CertCreate](MTY_CertCreate) | Create an `MTY_Cert`, a self-signed X.509 certificate. |  
| [MTY_CertDestroy](MTY_CertDestroy) | Destroy an `MTY_Cert`. |  
| [MTY_CertGetFingerprint](MTY_CertGetFingerprint) | Get the certificate's SHA-256 fingerprint. |  
| [MTY_TLSCreate](MTY_TLSCreate) | Create an `MTY_TLS` context for secure data transfer. |  
| [MTY_TLSDestroy](MTY_TLSDestroy) | Destroy an `MTY_TLS` context. |  
| [MTY_TLSHandshake](MTY_TLSHandshake) | Perform the next step in the TLS handshake. |  
| [MTY_TLSEncrypt](MTY_TLSEncrypt) | Encrypt data with the current TLS context. |  
| [MTY_TLSDecrypt](MTY_TLSDecrypt) | Decrypt data with the current TLS context. |  
| [MTY_IsTLSHandshake](MTY_IsTLSHandshake) | Check if a buffer is a TLS 1.2 or DTLS 1.2 handshake message. |  
| [MTY_IsTLSApplicationData](MTY_IsTLSApplicationData) | Check if a buffer is a TLS 1.2 or DTLS 1.2 application data message. |  
### Enumerations  
| Name | Brief |  
| ---- | ----- |  
| [MTY_TLSProtocol](MTY_TLSProtocol) | TLS protocols. |  
### Function Typedefs  
| Name | Brief |  
| ---- | ----- |  
| [MTY_TLSWriteFunc](MTY_TLSWriteFunc) | Function called when TLS handshake data is ready to be sent. |  
### Literals  
| Name | Value | Details |  
| ---- | ----- | ------- |  
| `MTY_FINGERPRINT_MAX` | `112` | Maximum size of the string set by [`MTY_CertGetFingerprint`](MTY_CertGetFingerprint). |  
