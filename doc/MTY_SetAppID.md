Set the app's `id`.  

The app's `id`, or "Application User Model ID" on Windows is important for proper toast behavior. It is used by Windows to pair the current process to its concept of an application. In order for toasts to work properly on modern versions of Windows, a shortcut (.lnk) also assigned this same `id` must be present in the user's start menu.  

```C  
void MTY_SetAppID(
    const char * id
);
```  
## Parameters  
**`id` (`const char *`)**  

The app's `id`.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

