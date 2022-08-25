Fill an [`MTY_Frame`](MTY_Frame) taking the current display settings into account.  

The returned [`MTY_Frame`](MTY_Frame) can be passed directly to [`MTY_WindowCreate`](MTY_WindowCreate) or [`MTY_WindowSetFrame`](MTY_WindowSetFrame).  

```C  
MTY_Frame MTY_MakeDefaultFrame(
    int32_t  x,
    int32_t  y,
    uint32_t w,
    uint32_t h,
    float    maxHeight
);
```  
## Parameters  
**`x` (`int32_t`)**  

The window's horizontal offset from the center of the primary screen.  
###  
**`y` (`int32_t`)**  

The window's vertical offset from the center of the primary screen.  
###  
**`w` (`uint32_t`)**  

The window's unscaled width.  
###  
**`h` (`uint32_t`)**  

The window's unscaled height.  
###  
**`maxHeight` (`float`)**  

Between 0.0f and 1.0f, limit the frame's height to a percentage of the primary screen's height. The frame's width is adjusted accordingly keeping the original aspect ratio intact. This calculation is based on the final scaled height of the window.  
###  
## Return value  
**[`MTY_Frame`](MTY_Frame)**  

[`MTY_Frame`](MTY_Frame) taking the current display settings into account.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

