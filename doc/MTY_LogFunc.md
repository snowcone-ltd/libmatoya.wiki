Function called when a new log message is available.  

```C  
typedef void (*MTY_LogFunc)(
    const char * msg,
    void *       opaque
);
```  
## Parameters  
**`msg` (`const char *`)**  

The formatted log message.  
###  
**`opaque` (`void *`)**  

Pointer set via [`MTY_SetLogFunc`](MTY_SetLogFunc).  
###  
## See also  
[Module: Log](Log)  

