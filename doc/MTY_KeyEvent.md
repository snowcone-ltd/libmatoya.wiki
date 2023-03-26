Key event.  

```C  
typedef struct {
    MTY_Key  key;
    MTY_Mod  mod;
    uint32_t vkey;
    bool     pressed;
} MTY_KeyEvent;
```  
## Members  
**`key` ([`MTY_Key`](MTY_Key))**  

The key that has been pressed or released.  
###  
**`mod` ([`MTY_Mod`](MTY_Mod))**  

Modifiers in effect.  
###  
**`vkey` (`uint32_t`)**  

The OS specific virtual code. Windows, macOS, and Linux only.  
###  
**`pressed` (`bool`)**  

State of the key.  
###  
## See also  
[Module: App](App)  

