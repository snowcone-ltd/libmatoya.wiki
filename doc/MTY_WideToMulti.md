Convert a wide character string to its UTF-8 equivalent.  

```C  
bool MTY_WideToMulti(
    const wchar_t * src,
    char *          dst,
    size_t          size
);
```  
## Parameters  
**`src` (`const wchar_t *`)**  

Source wide character string.  
###  
**`dst` (`char *`)**  

Destination UTF-8 string.  
###  
**`size` (`size_t`)**  

Size in bytes of `dst`.  
###  
## Return value  
**`bool`**  

Returns `true` on success, `false` on failure. Call [`MTY_GetLog`](MTY_GetLog) for details.

 Even if a proper UTF-8 conversion fails, this function attempts to fill `dst` with a best effort conversion.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Memory](Memory)  

