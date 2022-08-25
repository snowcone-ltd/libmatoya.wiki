Get a list of all files and directories contained in a path.  

```C  
MTY_FileList *MTY_GetFileList(
    const char * path,
    const char * filter
);
```  
## Parameters  
**`path` (`const char *`)**  

Path to a directory.  
###  
**`filter` (`const char *`)**  

Substring that must match each file that should be returned. All directories will be returned regardless of this filter. May be `NULL` for no filter.  
###  
## Return value  
**[`MTY_FileList *`](MTY_FileList)**  

On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned [`MTY_FileList`](MTY_FileList) must be destroyed with [`MTY_FreeFileList`](MTY_FreeFileList).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: File](File)  

