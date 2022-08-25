Application, window, and input management.  

Use these function to create a "`libmatoya` app", which handles window creation and input event handling via an [`MTY_EventFunc`](MTY_EventFunc). This module wrangles many different dependencies under the hood responsible for input handling, graphics API context creation, window creation, and event loop processing.  

### Functions  
| Name | Brief |  
| ---- | ----- |  
| [MTY_AppCreate](MTY_AppCreate) | Create an `MTY_App` that handles input and window creation. |  
| [MTY_AppDestroy](MTY_AppDestroy) | Destroy an `MTY_App`. |  
| [MTY_AppRun](MTY_AppRun) | Run the app and begin executing its [`MTY_AppFunc`](MTY_AppFunc) and [`MTY_EventFunc`](MTY_EventFunc). |  
| [MTY_AppSetTimeout](MTY_AppSetTimeout) | Set the frequency of an app's [`MTY_AppFunc`](MTY_AppFunc) if it is not blocked by other means. |  
| [MTY_AppIsActive](MTY_AppIsActive) | Check if an app is currently focused and in the foreground. |  
| [MTY_AppActivate](MTY_AppActivate) | Activate or deactivate the app. |  
| [MTY_AppSetTray](MTY_AppSetTray) | Set a system tray icon for the app. |  
| [MTY_AppRemoveTray](MTY_AppRemoveTray) | Remove the tray icon associated with the app. |  
| [MTY_AppSendNotification](MTY_AppSendNotification) | Send a system-wide notification (toast). |  
| [MTY_AppGetClipboard](MTY_AppGetClipboard) | Get the current text content of the clipboard. |  
| [MTY_AppSetClipboard](MTY_AppSetClipboard) | Set the current text content of the clipboard. |  
| [MTY_AppStayAwake](MTY_AppStayAwake) | Keep the system from going to sleep. |  
| [MTY_AppGetDetachState](MTY_AppGetDetachState) | Get the app's current detach state. |  
| [MTY_AppSetDetachState](MTY_AppSetDetachState) | Detach mouse/keyboard grab or relative mouse behavior temporarily. |  
| [MTY_AppIsMouseGrabbed](MTY_AppIsMouseGrabbed) | Check if the mouse is grabbed. |  
| [MTY_AppGrabMouse](MTY_AppGrabMouse) | Grab the mouse, preventing the cursor from exiting the current window. |  
| [MTY_AppGetRelativeMouse](MTY_AppGetRelativeMouse) | Check if relative mouse mode is set. |  
| [MTY_AppSetRelativeMouse](MTY_AppSetRelativeMouse) | Set relative mouse mode on or off. |  
| [MTY_AppSetPNGCursor](MTY_AppSetPNGCursor) | Set the app's cursor to a PNG image. |  
| [MTY_AppUseDefaultCursor](MTY_AppUseDefaultCursor) | Temporarily use the system's default cursor. |  
| [MTY_AppShowCursor](MTY_AppShowCursor) | Show or hide the cursor. |  
| [MTY_AppCanWarpCursor](MTY_AppCanWarpCursor) | Check if the app is able to warp the cursor. |  
| [MTY_AppIsKeyboardGrabbed](MTY_AppIsKeyboardGrabbed) | Check if the keyboard is currently grabbed. |  
| [MTY_AppGrabKeyboard](MTY_AppGrabKeyboard) | Grab the keyboard, capturing certain keys usually handled by the OS. |  
| [MTY_AppGetHotkey](MTY_AppGetHotkey) | Get a previously set hotkey's `id`. |  
| [MTY_AppSetHotkey](MTY_AppSetHotkey) | Set a hotkey combination. |  
| [MTY_AppRemoveHotkeys](MTY_AppRemoveHotkeys) | Remove all hotkeys. |  
| [MTY_AppEnableGlobalHotkeys](MTY_AppEnableGlobalHotkeys) | Temporarily enable or disable the currently set globally scoped hotkeys. |  
| [MTY_AppIsSoftKeyboardShowing](MTY_AppIsSoftKeyboardShowing) | Check if the software keyboard is showing. |  
| [MTY_AppShowSoftKeyboard](MTY_AppShowSoftKeyboard) | Show or hide the software keyboard. |  
| [MTY_AppGetOrientation](MTY_AppGetOrientation) | Get the device's orientation. |  
| [MTY_AppSetOrientation](MTY_AppSetOrientation) | Set the devices orientation. |  
| [MTY_AppRumbleController](MTY_AppRumbleController) | Set the rumble state on a controller. |  
| [MTY_AppIsPenEnabled](MTY_AppIsPenEnabled) | Check if pen events are enabled. |  
| [MTY_AppEnablePen](MTY_AppEnablePen) | Enable or disable pen events. |  
| [MTY_AppGetInputMode](MTY_AppGetInputMode) | Get the app's current mobile input mode. |  
| [MTY_AppSetInputMode](MTY_AppSetInputMode) | Set the app's current mobile input mode. |  
| [MTY_WindowCreate](MTY_WindowCreate) | Create an [`MTY_Window`](App#basic-typedefs), the primary interactive view of an application. |  
| [MTY_WindowDestroy](MTY_WindowDestroy) | Destroy an [`MTY_Window`](App#basic-typedefs). |  
| [MTY_WindowGetSize](MTY_WindowGetSize) | Get a window's width and height. |  
| [MTY_WindowGetPosition](MTY_WindowGetPosition) | Get the `x` and `y` coordinates of the window's top left corner. |  
| [MTY_WindowGetScreenSize](MTY_WindowGetScreenSize) | Get the width and height of the screen where the window currently resides. |  
| [MTY_WindowGetScreenScale](MTY_WindowGetScreenScale) | Get the scaling factor of the screen where the window currently resides. |  
| [MTY_WindowSetTitle](MTY_WindowSetTitle) | Set the window's title. |  
| [MTY_WindowIsVisible](MTY_WindowIsVisible) | Check if the window is at least partially visible. |  
| [MTY_WindowIsActive](MTY_WindowIsActive) | Check if the window is currently in the foreground and focused. |  
| [MTY_WindowActivate](MTY_WindowActivate) | Activate or deactivate a window. |  
| [MTY_WindowExists](MTY_WindowExists) | Check if the window exists. |  
| [MTY_WindowIsFullscreen](MTY_WindowIsFullscreen) | Check if the window is in fullscreen mode. |  
| [MTY_WindowSetFullscreen](MTY_WindowSetFullscreen) | Put a window into or out of fullscreen mode. |  
| [MTY_WindowWarpCursor](MTY_WindowWarpCursor) | Move the cursor to a specified location within a window. |  
| [MTY_WindowGetDevice](MTY_WindowGetDevice) | Get the window's rendering device. |  
| [MTY_WindowGetContext](MTY_WindowGetContext) | Get the window's rendering context. |  
| [MTY_WindowGetSurface](MTY_WindowGetSurface) | Get the window's drawing surface. |  
| [MTY_WindowDrawQuad](MTY_WindowDrawQuad) | Wrapped [`MTY_RendererDrawQuad`](MTY_RendererDrawQuad) for the window. |  
| [MTY_WindowDrawUI](MTY_WindowDrawUI) | Wrapped [`MTY_RendererDrawUI`](MTY_RendererDrawUI) for the window. |  
| [MTY_WindowHasUITexture](MTY_WindowHasUITexture) | Wraped [`MTY_RendererHasUITexture`](MTY_RendererHasUITexture) for the window. |  
| [MTY_WindowSetUITexture](MTY_WindowSetUITexture) | Wrapped [`MTY_RendererSetUITexture`](MTY_RendererSetUITexture) for the window. |  
| [MTY_WindowMakeCurrent](MTY_WindowMakeCurrent) | Make the window's context current or not current on the calling thread. |  
| [MTY_WindowPresent](MTY_WindowPresent) | Present all pending draw operations. |  
| [MTY_WindowGetGFX](MTY_WindowGetGFX) | Get the current graphics API in use by the window. |  
| [MTY_WindowSetGFX](MTY_WindowSetGFX) | Set the window's graphics API. |  
| [MTY_WindowGetContextState](MTY_WindowGetContextState) | Get the graphics context's current state. |  
| [MTY_HotkeyToString](MTY_HotkeyToString) | Get the string representation of a key combination. |  
| [MTY_SetAppID](MTY_SetAppID) | Set the app's `id`. |  
| [MTY_PrintEvent](MTY_PrintEvent) | Print an [`MTY_Event`](MTY_Event) to `stdout`. |  
| [MTY_GLGetProcAddress](MTY_GLGetProcAddress) | If using [`MTY_GFX_GL`](MTY_GFX), retrieve a GL function by its name. |  
### Structures  
| Name | Brief |  
| ---- | ----- |  
| [MTY_KeyEvent](MTY_KeyEvent) | Key event. |  
| [MTY_ScrollEvent](MTY_ScrollEvent) | Scroll event. |  
| [MTY_ButtonEvent](MTY_ButtonEvent) | Button event. |  
| [MTY_MotionEvent](MTY_MotionEvent) | Motion event. |  
| [MTY_DropEvent](MTY_DropEvent) | File drop event. |  
| [MTY_Axis](MTY_Axis) | Controller axis. |  
| [MTY_ControllerEvent](MTY_ControllerEvent) | Controller state event. |  
| [MTY_PenEvent](MTY_PenEvent) | Pen event. |  
| [MTY_Event](MTY_Event) | App event encapsulating all event types. |  
| [MTY_MenuItem](MTY_MenuItem) | Menu item on a tray's menu. |  
| [MTY_WindowDesc](MTY_WindowDesc) | Window creation options. |  
### Enumerations  
| Name | Brief |  
| ---- | ----- |  
| [MTY_EventType](MTY_EventType) | App events. |  
| [MTY_Key](MTY_Key) | Keyboard keys. |  
| [MTY_Mod](MTY_Mod) | Key modifiers. |  
| [MTY_Button](MTY_Button) | Mouse buttons. |  
| [MTY_CType](MTY_CType) | Controller types. |  
| [MTY_CButton](MTY_CButton) | Standardized controller buttons. |  
| [MTY_CAxis](MTY_CAxis) | Standardized controller axes. |  
| [MTY_PenFlag](MTY_PenFlag) | Pen attributes. |  
| [MTY_DetachState](MTY_DetachState) | Window keyboard/mouse detach states. |  
| [MTY_Orientation](MTY_Orientation) | Mobile device orientations. |  
| [MTY_Scope](MTY_Scope) | Scope of an operation. |  
| [MTY_Origin](MTY_Origin) | Origin point for window positioning. |  
| [MTY_InputMode](MTY_InputMode) | Mobile input modes. |  
| [MTY_ContextState](MTY_ContextState) | State of a window's graphics context. |  
### Function Typedefs  
| Name | Brief |  
| ---- | ----- |  
| [MTY_AppFunc](MTY_AppFunc) | Function called once per message cycle. |  
| [MTY_MenuItemCheckedFunc](MTY_MenuItemCheckedFunc) | Function called to test if a tray menu item should be checked. |  
| [MTY_EventFunc](MTY_EventFunc) | Function called for each event sent to the app. |  
### Basic Typedefs  
| Name | Type |  
| ---- | ---- |  
| `MTY_Window` | `int8_t` |  
### Literals  
| Name | Value | Details |  
| ---- | ----- | ------- |  
| `MTY_WINDOW_MAX` | `8` | Maximum number of windows that can be created. |  
