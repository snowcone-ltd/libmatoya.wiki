Check if a registered application name is set to run on system startup.  

```C  
bool MTY_GetRunOnStartup(
    const char * name
);
```  
## Parameters  
**`name` (`const char *`)**  

The application name set via [`MTY_SetRunOnStartup`](MTY_SetRunOnStartup).  
###  
## Return value  
**`bool`**  

Registered application name is set to run on system startup.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp;  
## See also  
[Module: System](System)  

