Create an `MTY_TLS` context for secure data transfer.  

Currently this interface only supports the client end of the TLS protocol.  

```C  
MTY_TLS *MTY_TLSCreate(
    MTY_TLSProtocol proto,
    MTY_Cert *      cert,
    const char *    host,
    const char *    peerFingerprint,
    uint32_t        mtu
);
```  
## Parameters  
**`proto` ([`MTY_TLSProtocol`](MTY_TLSProtocol))**  

TLS protocol, currently a choice between stream oriented TLS and datagram oriented DTLS.  
###  
**`cert` (`MTY_Cert *`)**  

An `MTY_Cert` to set during the client handshake. May be `NULL` for no client cert.  
###  
**`host` (`const char *`)**  

The peer's hostname. This is an important security feature and must be set for TLS. For DTLS, it may be `NULL`.  
###  
**`peerFingerprint` (`const char *`)**  

Fingerprint string to verify the peer's cert. May be `NULL` for no cert verification.  
###  
**`mtu` (`uint32_t`)**  

Specify the UDP maximum transmission unit for DTLS. Ignored for TLS.  
###  
## Return value  
**`MTY_TLS *`**  

On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned `MTY_TLS` context must be destroyed with [`MTY_TLSDestroy`](MTY_TLSDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: TLS](TLS)  

