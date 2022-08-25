Decrypt cipher text with a nonce and GCM tag using AES-GCM-128.  

```C  
bool MTY_AESGCMDecrypt(
    MTY_AESGCM * ctx,
    const void * nonce,
    const void * cipherText,
    size_t       size,
    const void * tag,
    void *       plainText
);
```  
## Parameters  
**`ctx` (`MTY_AESGCM *`)**  

An `MTY_AESGCM` context.  
###  
**`nonce` (`const void *`)**  

This buffer must be 12 bytes and it must match the `nonce` used during encryption.  
###  
**`cipherText` (`const void *`)**  

The input data to be decrypted.  
###  
**`size` (`size_t`)**  

Size in bytes of `cipherText`.  
###  
**`tag` (`const void *`)**  

The GCM tag to authenticate against. This buffer must be 16 bytes.  
###  
**`plainText` (`void *`)**  

Output buffer for the decrypted data, always the same size as `cipherText`.  
###  
## Return value  
**`bool`**  

Returns `true` on success, `false` on failure. Call [`MTY_GetLog`](MTY_GetLog) for details.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Crypto](Crypto)  

