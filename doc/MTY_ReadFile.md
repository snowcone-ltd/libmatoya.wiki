Read the entire contents of a file.  

This function reads the file in binary mode.  

```C  
void *MTY_ReadFile(
    const char * path,
    size_t *     size
);
```  
## Parameters  
**`path` (`const char *`)**  

Path to the file.  
###  
**`size` (`size_t *`)**  

Set to the size in bytes of the returned buffer.  
###  
## Return value  
**`void *`**  

The buffer always has its final byte set to 0, allowing you to treat it like a string. This extra byte is not counted in the returned `size`.

 On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: File](File)  

