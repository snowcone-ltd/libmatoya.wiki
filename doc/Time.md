High precision time stamps. Sleep.  

### Functions  
| Name | Brief |  
| ---- | ----- |  
| [MTY_GetTime](MTY_GetTime) | Get a high precision time stamp. |  
| [MTY_TimeDiff](MTY_TimeDiff) | Get the difference between two [`MTY_Time`](Time#basic-typedefs) stamps in milliseconds. |  
| [MTY_Sleep](MTY_Sleep) | Suspend the current thread. |  
| [MTY_PreciseSleep](MTY_PreciseSleep) | Suspend the current thread with high precision. |  
| [MTY_SetTimerResolution](MTY_SetTimerResolution) | Set the sleep precision of all waitable objects. |  
| [MTY_RevertTimerResolution](MTY_RevertTimerResolution) | Revert the precision set via [`MTY_SetTimerResolution`](MTY_SetTimerResolution). |  
### Basic Typedefs  
| Name | Type |  
| ---- | ---- |  
| `MTY_Time` | `int64_t` |  
