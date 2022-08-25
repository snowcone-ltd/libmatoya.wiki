Window creation options.  

```C  
typedef struct {
    const char * title;
    MTY_Origin   origin;
    MTY_GFX      api;
    uint32_t     width;
    uint32_t     height;
    uint32_t     minWidth;
    uint32_t     minHeight;
    uint32_t     x;
    uint32_t     y;
    float        maxHeight;
    bool         fullscreen;
    bool         hidden;
    bool         vsync;
} MTY_WindowDesc;
```  
## Members  
**`title` (`const char *`)**  

The title of the window.  
###  
**`origin` ([`MTY_Origin`](MTY_Origin))**  

The window's origin determining its `x` and `y` position.  
###  
**`api` ([`MTY_GFX`](MTY_GFX))**  

Graphics API set on creation.  
###  
**`width` (`uint32_t`)**  

Window width.  
###  
**`height` (`uint32_t`)**  

Window height.  
###  
**`minWidth` (`uint32_t`)**  

Minimum window width.  
###  
**`minHeight` (`uint32_t`)**  

Minimum window height.  
###  
**`x` (`uint32_t`)**  

The window's horizontal position per its `origin`.  
###  
**`y` (`uint32_t`)**  

The window's vertical position per its `origin`.  
###  
**`maxHeight` (`float`)**  

The maximum height of the window expressed as a percentage of of the screen height.  
###  
**`fullscreen` (`bool`)**  

Window is created as a fullscreen window.  
###  
**`hidden` (`bool`)**  

Window should be created hidden. If this is set it will not be activated when it is created.  
###  
**`vsync` (`bool`)**  

[`MTY_WindowPresent`](MTY_WindowPresent) should wait for monitor's next refresh cycle.  
###  
## See also  
[Module: App](App)  

