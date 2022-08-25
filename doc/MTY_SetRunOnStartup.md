Set an application to run on system startup.  

```C  
void MTY_SetRunOnStartup(
    const char * name,
    const char * path,
    const char * args
);
```  
## Parameters  
**`name` (`const char *`)**  

An arbitrary application name.  
###  
**`path` (`const char *`)**  

Path to the executable that should be launched. May be `NULL` to remove the application from system startup.  
###  
**`args` (`const char *`)**  

Argument string for the executable specified in `path`. This may be multiple command line arguments separated by spaces. May be `NULL` if `path` is also `NULL`.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp;  
## See also  
[Module: System](System)  

