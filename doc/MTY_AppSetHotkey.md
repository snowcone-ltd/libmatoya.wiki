Set a hotkey combination.  

Globally scoped hotkeys are only available on Windows.  

```C  
void MTY_AppSetHotkey(
    MTY_App * ctx,
    MTY_Scope scope,
    MTY_Mod   mod,
    MTY_Key   key,
    uint32_t  id
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`scope` ([`MTY_Scope`](MTY_Scope))**  

Global or local scope.  
###  
**`mod` ([`MTY_Mod`](MTY_Mod))**  

Hotkey modifier.  
###  
**`key` ([`MTY_Key`](MTY_Key))**  

Hotkey key.  
###  
**`id` (`uint32_t`)**  

An `id` associated with the hotkey that comes back when the key combination is pressed via an [`MTY_EVENT_HOTKEY`](MTY_EventType).  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

