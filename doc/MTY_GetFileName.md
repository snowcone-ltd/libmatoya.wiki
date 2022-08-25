Parse a path and extract the file name with or without the extension.  

```C  
const char *MTY_GetFileName(
    const char * path,
    bool         extension
);
```  
## Parameters  
**`path` (`const char *`)**  

Path to a file.  
###  
**`extension` (`bool`)**  

If interested in the extension, `true`, otherwise `false` to remove the file extension.  
###  
## Return value  
**`const char *`**  

This buffer is allocated in thread local storage and must not be freed.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: File](File)  

