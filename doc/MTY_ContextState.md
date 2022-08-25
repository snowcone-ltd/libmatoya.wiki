State of a window's graphics context.  

On most platforms, changes to the context state are rare but are possible on extreme events like the GPU getting removed. On Android the context can be recreated frequently when the app moves in and out of focus.  

| Name | Value | Details |  
| ---- | ----- | ------- |  
| `MTY_CONTEXT_STATE_NORMAL` | `0` | The graphics context is operating normally.  
| `MTY_CONTEXT_STATE_REFRESH` | `1` | The surface has been altered and needs to be presented.  
| `MTY_CONTEXT_STATE_NEW` | `2` | The graphics context has been completely recreated and has lost any previously loaded textures and state.  
## See also  
[Module: App](App)  

