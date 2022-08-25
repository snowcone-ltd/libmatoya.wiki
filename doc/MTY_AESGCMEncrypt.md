Encrypt plain text with a nonce using AES-GCM-128 and output the GCM tag.  

```C  
bool MTY_AESGCMEncrypt(
    MTY_AESGCM * ctx,
    const void * nonce,
    const void * plainText,
    size_t       size,
    void *       tag,
    void *       cipherText
);
```  
## Parameters  
**`ctx` (`MTY_AESGCM *`)**  

An `MTY_AESGCM` context.  
###  
**`nonce` (`const void *`)**  

A buffer used as salt during encryption. This buffer must be 12 bytes, and it MUST be different for each call to this function using the same `MTY_AESGCM` context.  
###  
**`plainText` (`const void *`)**  

The input data to be encrypted.  
###  
**`size` (`size_t`)**  

Size in bytes of `plainText`.  
###  
**`tag` (`void *`)**  

Buffer that will hold the GCM tag. This buffer must be 16 bytes.  
###  
**`cipherText` (`void *`)**  

Output buffer for the encrypted data, always the same size as `plainText`.  
###  
## Return value  
**`bool`**  

Returns `true` on success, `false` on failure. Call [`MTY_GetLog`](MTY_GetLog) for details.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: Crypto](Crypto)  

