Create an `MTY_Cert`, a self-signed X.509 certificate.  

This certificate is suitable for a WebRTC style peer-to-peer negotiation.  

```C  
MTY_Cert *MTY_CertCreate(void);
```  
## Return value  
**`MTY_Cert *`**  

On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned `MTY_Cert` must be destroyed with [`MTY_CertDestroy`](MTY_CertDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: DTLS](DTLS)  

