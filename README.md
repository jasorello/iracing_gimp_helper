# Jason's iRacing Paint Helper for Gimp
This is a Gimp 3.x plugin that has two major functions:

1. Enable quick-exports to iRacing from a paint template, including spec mapping
2. Initialization of an iRacing-supplied template into a format supported by the export step


## Installation
This plugin requires Gimp 3.x. If you're on 2.x, you can try to stumble through using the previous version in [legacy](legacy/iracing_helper.py).

### Steps:

1. Add this directory as a plugin directory in Gimp
    - Edit -> Preferences -> Folders -> Plugin Directories
1. This will add the two functions of the plugin under Tools -> iRacing
1. Optional: Add keyboard shortcuts for the functions (I recommend the export function, at least).
    - Edit -> Keyboard Shortcuts
1. Download the paint template from iRacing for the car you wish to paint.
1. Run the Initialize function from the plugin, which will import the template layers/channels from template.zip
1. Update the META group contents for your environment, this includes values that tell the script where to export your paint so it's found correctly by iRacing

## Usage and How it Works

### Designing a pattern, choosing a color and spec map.
This plugin enables a specific workflow when painting. You design the car's pattern using layers prefixed with `P#` in the `Car Pattern`
layer group. These will be the real colors you want on the car, distinct from the previous RGB channel based implementation. I found vector layers to be very helpful here.

![Car pattern layout](doc/design.png)

#### Mirrored design
Optionally you can name a pattern group with `;` characters indicating a set of transforms. Currently limited to flip and move. On export, these layer groups will be transformed as declared, allowing you to paint a single side of the car and mirror it automatically

#### Spec layers
For each distinct `P#` in your pattern, duplicate the spec group and give it the same `P#` to automatically have the spec layer masked to the that part of the car's pattern.

Note that you should keep the order of the spec layers matching to the layers of your paint, otherwise you may get gross results.
![Spec pattern layout](doc/spec.png)
### Decals
Decals should go in "Livery -> Paint -> Decals". They will automatically have a spec layer updated for them so that they stand out from the base design