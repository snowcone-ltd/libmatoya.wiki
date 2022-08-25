If using [`MTY_GFX_GL`](MTY_GFX), retrieve a GL function by its name.  

A GL context (WGL, GLX, EGL) must be active on the current thread for this function to work properly.  

```C  
void *MTY_GLGetProcAddress(
    const char * name
);
```  
## Parameters  
**`name` (`const char *`)**  

The name of the GL function, i.e. `glGenFramebuffers`.  
###  
## Return value  
**`void *`**  

A pointer a function retrieved from the current GL context, or `NULL` if the symbol was not found.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

