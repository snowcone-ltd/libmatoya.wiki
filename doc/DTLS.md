DTLS protocol wrapper.  

This module performs no IO and acts as a DTLS engine that requires you to feed it input and in turn will output data suitable for sending over a network.  

### Functions  
| Name | Brief |  
| ---- | ----- |  
| [MTY_CertCreate](MTY_CertCreate) | Create an `MTY_Cert`, a self-signed X.509 certificate. |  
| [MTY_CertDestroy](MTY_CertDestroy) | Destroy an `MTY_Cert`. |  
| [MTY_CertGetFingerprint](MTY_CertGetFingerprint) | Get the certificate's SHA-256 fingerprint. |  
| [MTY_DTLSCreate](MTY_DTLSCreate) | Create an `MTY_DTLS` context for secure data transfer. |  
| [MTY_DTLSDestroy](MTY_DTLSDestroy) | Destroy an `MTY_DTLS` context. |  
| [MTY_DTLSHandshake](MTY_DTLSHandshake) | Perform the next step in the DTLS handshake. |  
| [MTY_DTLSEncrypt](MTY_DTLSEncrypt) | Encrypt data with the current DTLS context. |  
| [MTY_DTLSDecrypt](MTY_DTLSDecrypt) | Decrypt data with the current DTLS context. |  
| [MTY_IsDTLSHandshake](MTY_IsDTLSHandshake) | Check if a buffer is a DTLS 1.2 handshake message. |  
| [MTY_IsDTLSApplicationData](MTY_IsDTLSApplicationData) | Check if a buffer is a DTLS 1.2 application data message. |  
### Function Typedefs  
| Name | Brief |  
| ---- | ----- |  
| [MTY_DTLSWriteFunc](MTY_DTLSWriteFunc) | Function called when DTLS handshake data is ready to be sent. |  
### Literals  
| Name | Value | Details |  
| ---- | ----- | ------- |  
| `MTY_FINGERPRINT_MAX` | `112` | Maximum size of the string set by [`MTY_CertGetFingerprint`](MTY_CertGetFingerprint). |  
