Button event.  

```C  
typedef struct {
    MTY_Button button;
    int32_t    x;
    int32_t    y;
    bool       pressed;
} MTY_ButtonEvent;
```  
## Members  
**`button` ([`MTY_Button`](MTY_Button))**  

The button that has been pressed or released.  
###  
**`x` (`int32_t`)**  

Horizontal position in the client area window.  
###  
**`y` (`int32_t`)**  

Vertical position in the client area of the window.  
###  
**`pressed` (`bool`)**  

State of the button.  
###  
## See also  
[Module: App](App)  

