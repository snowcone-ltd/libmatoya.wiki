Get the certificate's SHA-256 fingerprint.  

This function will safely truncate overflows with a null character.  

```C  
void MTY_CertGetFingerprint(
    MTY_Cert * ctx,
    char *     fingerprint,
    size_t     size
);
```  
## Parameters  
**`ctx` (`MTY_Cert *`)**  

An `MTY_Cert`.  
###  
**`fingerprint` (`char *`)**  

Output buffer to receive the fingerprint. This buffer can be of size [`MTY_FINGERPRINT_MAX`](DTLS#literals).  
###  
**`size` (`size_t`)**  

Size in bytes of `fingerprint`.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: DTLS](DTLS)  

