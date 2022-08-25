Encrypt data with the current TLS context.  

```C  
bool MTY_TLSEncrypt(
    MTY_TLS *    ctx,
    const void * in,
    size_t       inSize,
    void *       out,
    size_t       outSize,
    size_t *     written
);
```  
## Parameters  
**`ctx` (`MTY_TLS *`)**  

An `MTY_TLS` context.  
###  
**`in` (`const void *`)**  

Input plain text data.  
###  
**`inSize` (`size_t`)**  

Size in bytes of `in`.  
###  
**`out` (`void *`)**  

Output encrypted TLS message.  
###  
**`outSize` (`size_t`)**  

Size in bytes of `out`.  
###  
**`written` (`size_t *`)**  

Set to the number of bytes written to `out`.  
###  
## Return value  
**`bool`**  

Returns `true` on success, `false` on failure. Call [`MTY_GetLog`](MTY_GetLog) for details.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: TLS](TLS)  

