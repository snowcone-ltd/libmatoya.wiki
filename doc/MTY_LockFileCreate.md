Create an `MTY_LockFile` for signaling resource ownership across processes.  

The process that holds the lock will continue to hold the lock unil [`MTY_LockFileDestroy`](MTY_LockFileDestroy) is called or the process terminates. The lock file will be created if it does not exist.  

```C  
MTY_LockFile *MTY_LockFileCreate(
    const char * path,
    MTY_FileMode mode
);
```  
## Parameters  
**`path` (`const char *`)**  

Path to the lock file.  
###  
**`mode` ([`MTY_FileMode`](MTY_FileMode))**  

Choose between exclusive or shared read access.  
###  
## Return value  
**`MTY_LockFile *`**  

On failure, `NULL` is returned. Call [`MTY_GetLog`](MTY_GetLog) for details.

 The returned `MTY_LockFile` must be destroyed with [`MTY_LockFileDestroy`](MTY_LockFileDestroy).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: File](File)  

