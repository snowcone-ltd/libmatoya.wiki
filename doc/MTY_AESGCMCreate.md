Create an `MTY_AESGCM` context for AES-GCM-128 encryption/decryption.  

```C  
MTY_AESGCM *MTY_AESGCMCreate(
    const void * key
);
```  
## Parameters  
**`key` (`const void *`)**  

The secret key to use for encryption. This buffer must be 16 bytes, the size necessary for AES-128.  
###  
## Return value  
**`MTY_AESGCM *`**  

On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned `MTY_AESGCM` context must be destroyed with [`MTY_AESGCMDestroy`](MTY_AESGCMDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Crypto](Crypto)  

