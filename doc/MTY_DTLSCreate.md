Create an `MTY_DTLS` context for secure data transfer.  

```C  
MTY_DTLS *MTY_DTLSCreate(
    MTY_Cert *   cert,
    const char * peerFingerprint,
    uint32_t     mtu
);
```  
## Parameters  
**`cert` (`MTY_Cert *`)**  

An `MTY_Cert` to set during the handshake. May be `NULL` for no client cert.  
###  
**`peerFingerprint` (`const char *`)**  

Fingerprint string to verify the peer's cert. May be `NULL` for no cert verification.  
###  
**`mtu` (`uint32_t`)**  

Specify the UDP maximum transmission unit.  
###  
## Return value  
**`MTY_DTLS *`**  

On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned `MTY_DTLS` context must be destroyed with [`MTY_DTLSDestroy`](MTY_DTLSDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: DTLS](DTLS)  

