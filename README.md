# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 15.8.3, run 72, commit a9f1de9
finished:      2026-12-31 19:39 UTC
job:           failure
test reached:  the test did not start

Steps of the job (success, failure, skipped):
  success    plan
  success    ready
  success    app
  success    code
  success    metal
  success    packages
  success    download
  failure    build

Exit codes:

Build ended with 65 after 2 min

Problems the test saw:
(no list)
```

## Build errors
```
Moblin/VideoEffects/ShapeEffect.swift:10:84: error: ambiguous use of operator '/'
Moblin/View/ControlBar/QuickButton/SceneEditor/SceneEditorView.swift:215:16: error: the compiler is unable to type-check this expression in reasonable time; try breaking up the expression into distinct sub-expressions
Moblin/View/Stream/Overlay/StreamOverlayNavigationView.swift:190:55: error: non-Sendable type 'MKMapItemRequest' cannot exit main actor-isolated context in call to nonisolated property 'mapItem'
Moblin/View/Stream/Overlay/StreamOverlayNavigationView.swift:190:63: error: non-Sendable type 'MKMapItem' of nonisolated property 'mapItem' cannot be sent to main actor-isolated context
error: lstat(dd/Build/Intermediates.noindex/Moblin.build/Release-iphonesimulator/Moblin.build/Objects-normal/arm64/Moblin.swiftmodule): No such file or directory (2) (in target 'Moblin' from project 'Moblin')
error: lstat(dd/Build/Intermediates.noindex/Moblin.build/Release-iphonesimulator/Moblin.build/Objects-normal/arm64/Moblin.swiftdoc): No such file or directory (2) (in target 'Moblin' from project 'Moblin')
error: lstat(dd/Build/Intermediates.noindex/Moblin.build/Release-iphonesimulator/Moblin.build/Objects-normal/arm64/Moblin.abi.json): No such file or directory (2) (in target 'Moblin' from project 'Moblin')
error: lstat(dd/Build/Intermediates.noindex/Moblin.build/Release-iphonesimulator/Moblin.build/Objects-normal/arm64/Moblin.swiftsourceinfo): No such file or directory (2) (in target 'Moblin' from project 'Moblin')
```

## Pictures
