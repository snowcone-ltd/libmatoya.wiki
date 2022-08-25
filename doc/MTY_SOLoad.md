Dynamically load a shared object.  

This function wraps `dlopen` on Unix and `LoadLibrary` on Windows.  

```C  
MTY_SO *MTY_SOLoad(
    const char * path
);
```  
## Parameters  
**`path` (`const char *`)**  

Path to the shared object. This can simply be the name of shared object if it is in one of the default library search paths.  
###  
## Return value  
**`MTY_SO *`**  

If the shared object can not be loaded or is not found, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned `MTY_SO` must be unloaded with [`MTY_SOUnload`](MTY_SOUnload).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: System](System)  

