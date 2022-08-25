Convert bytes to a Base64 string.  

This function will safely truncate overflows with a null character.  

```C  
void MTY_BytesToBase64(
    const void * bytes,
    size_t       size,
    char *       base64,
    size_t       base64Size
);
```  
## Parameters  
**`bytes` (`const void *`)**  

Input buffer.  
###  
**`size` (`size_t`)**  

Size in bytes of `bytes`.  
###  
**`base64` (`char *`)**  

Base64 string output buffer.  
###  
**`base64Size` (`size_t`)**  

Size in bytes of `base64`.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Crypto](Crypto)  

