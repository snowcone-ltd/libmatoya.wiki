Turn a platform integer into a readable string.  

```C  
const char *MTY_GetPlatformString(
    uint32_t platform
);
```  
## Parameters  
**`platform` (`uint32_t`)**  

Platform integer returned by [`MTY_GetPlatform`](MTY_GetPlatform) or [`MTY_GetPlatformNoWeb`](MTY_GetPlatformNoWeb). Bytes in the platform integer may be masked out to omit components of the string, i.e. a mask of 0xFFFF will create a string only with the version and not the OS, and a mask of 0xFF000000 will create a string only with the OS.  
###  
## Return value  
**`const char *`**  

Example format would be `Windows 10.0`.

 This buffer is allocated in thread local storage and must not be freed.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: System](System)  

