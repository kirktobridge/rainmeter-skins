[Variables]
Text=236,222,188
Muted=171,150,112
Gold=212,170,88
Good=242,160,58
Warn=226,200,120
Bad=236,84,44
Art=#@#Themes\Middle-earth\
StatusConnecting=What news from the Mark?
StatusIdle=The Riders rest at Edoras
StatusQueued=Arise, Riders of Th[\xE9]oden!
StatusRunning=Forth Eorlingas!
StatusFailed=A rider has fallen
StatusUnreachable=No word from the Mark
; set by daylight.lua: two scenes, how far one has faded into the other, and the daylight (0-255)
SceneA=dusk
SceneB=dusk
Blend=0
Light=0
; set by theme.lua
Fallen=0
Storm=0
Rider1=0
RiderX1=60
Pose1=ride
Rider2=0
RiderX2=60
Pose2=ride
Rider3=0
RiderX3=60
Pose3=ride
Rider4=0
RiderX4=60
Pose4=ride
Rider5=0
RiderX5=60
Pose5=ride

[MeasureDaylight]
Measure=Script
ScriptFile=#@#daylight.lua
UpdateDivider=20

[Strong]
FontFace=Almendra
FontWeight=700
FontSize=11
FontColor=#Text#,#Dim#
AntiAlias=1
DynamicVariables=1

[Number]
FontFace=Marcellus
FontSize=10
FontColor=#Text#,#Dim#
AntiAlias=1
DynamicVariables=1

[Small]
FontFace=Marcellus
FontSize=8
FontColor=#Muted#,#Dim#
AntiAlias=1
DynamicVariables=1

[SceneArtA]
Meter=Image
ImageName=#Art#scene-#SceneA#.png
X=0
Y=0
DynamicVariables=1

[SceneArtB]
Meter=Image
ImageName=#Art#scene-#SceneB#.png
X=0
Y=0
ImageAlpha=#Blend#
DynamicVariables=1

[FallenArt]
Meter=Image
ImageName=#Art#fallen-night.png
X=0
Y=0
ImageAlpha=(#Fallen#*(255-#Light#)/255)
DynamicVariables=1

[FallenArtDay]
Meter=Image
ImageName=#Art#fallen.png
X=0
Y=0
ImageAlpha=(#Fallen#*#Light#/255)
DynamicVariables=1

; one rider for each row, furthest first; X follows the run's progress
[Rider1]
Meter=Image
ImageName=#Art##Pose1#1-night.png
X=(#RiderX1#-35)
Y=0
ImageAlpha=(#Rider1#*(255-#Light#)/255)
DynamicVariables=1

[Rider1Day]
Meter=Image
ImageName=#Art##Pose1#1.png
X=(#RiderX1#-35)
Y=0
ImageAlpha=(#Rider1#*#Light#/255)
DynamicVariables=1

[Rider4]
Meter=Image
ImageName=#Art##Pose4#4-night.png
X=(#RiderX4#-35)
Y=0
ImageAlpha=(#Rider4#*(255-#Light#)/255)
DynamicVariables=1

[Rider4Day]
Meter=Image
ImageName=#Art##Pose4#4.png
X=(#RiderX4#-35)
Y=0
ImageAlpha=(#Rider4#*#Light#/255)
DynamicVariables=1

[Rider2]
Meter=Image
ImageName=#Art##Pose2#2-night.png
X=(#RiderX2#-35)
Y=0
ImageAlpha=(#Rider2#*(255-#Light#)/255)
DynamicVariables=1

[Rider2Day]
Meter=Image
ImageName=#Art##Pose2#2.png
X=(#RiderX2#-35)
Y=0
ImageAlpha=(#Rider2#*#Light#/255)
DynamicVariables=1

[Rider5]
Meter=Image
ImageName=#Art##Pose5#5-night.png
X=(#RiderX5#-35)
Y=0
ImageAlpha=(#Rider5#*(255-#Light#)/255)
DynamicVariables=1

[Rider5Day]
Meter=Image
ImageName=#Art##Pose5#5.png
X=(#RiderX5#-35)
Y=0
ImageAlpha=(#Rider5#*#Light#/255)
DynamicVariables=1

[Rider3]
Meter=Image
ImageName=#Art##Pose3#3-night.png
X=(#RiderX3#-35)
Y=0
ImageAlpha=(#Rider3#*(255-#Light#)/255)
DynamicVariables=1

[Rider3Day]
Meter=Image
ImageName=#Art##Pose3#3.png
X=(#RiderX3#-35)
Y=0
ImageAlpha=(#Rider3#*#Light#/255)
DynamicVariables=1

[StormArt]
Meter=Image
ImageName=#Art#storm.png
X=0
Y=0
ImageAlpha=#Storm#
DynamicVariables=1

; clear at the top, so the scene shows through
[Panel]
Meter=Image
ImageName=#Art#panel#Rows#.png
X=0
Y=0
DynamicVariables=1

[Title]
Meter=String
X=150
Y=54
StringAlign=Center
Text=Github Actions
FontFace=Uncial Antiqua
FontSize=23
FontColor=#Text#
StringEffect=Shadow
FontEffectColor=0,0,0,200
AntiAlias=1

[Status]
Meter=String
MeterStyle=Strong
X=150
Y=139
StringAlign=Center
Text=#Status#
FontSize=13
FontColor=#StatusColor#

[Summary]
Meter=String
MeterStyle=Number
X=150
Y=161
StringAlign=Center
Text=#Summary#
FontSize=8
FontColor=#SummaryColor#

[Row1Name]
Meter=String
MeterStyle=Strong
Group=Row1
LeftMouseUpAction=["#Url1#"]
X=22
Y=194
Text=#Name1#

[Row1Time]
Meter=String
MeterStyle=Number
Group=Row1
LeftMouseUpAction=["#Url1#"]
X=278
Y=194
StringAlign=Right
Text=#Time1#

[Row1Note]
Meter=String
MeterStyle=Small
Group=Row1
LeftMouseUpAction=["#Url1#"]
X=22
Y=213
Text=#Note1#

[Row1Left]
Meter=String
MeterStyle=Small
Group=Row1
LeftMouseUpAction=["#Url1#"]
X=278
Y=213
StringAlign=Right
Text=#Left1#

[Row1Bar]
Meter=Shape
Group=Row1
X=22
Y=230
DynamicVariables=1
Shape=Rectangle 0.5,2.5,255,7,3 | Fill Color 0,0,0,120 | StrokeWidth 1 | Stroke Color #Gold#,120
Shape2=Rectangle 2,4,(#Pct1#=0?0:Max(4,252*#Pct1#/100)),4,2 | Fill Color #Color1#,#Dim# | StrokeWidth 0

[Row2Name]
Meter=String
MeterStyle=Strong
Group=Row2
Hidden=1
LeftMouseUpAction=["#Url2#"]
X=22
Y=(#Rows#>=2?252:0)
Text=#Name2#

[Row2Time]
Meter=String
MeterStyle=Number
Group=Row2
Hidden=1
LeftMouseUpAction=["#Url2#"]
X=278
Y=(#Rows#>=2?252:0)
StringAlign=Right
Text=#Time2#

[Row2Note]
Meter=String
MeterStyle=Small
Group=Row2
Hidden=1
LeftMouseUpAction=["#Url2#"]
X=22
Y=(#Rows#>=2?271:0)
Text=#Note2#

[Row2Left]
Meter=String
MeterStyle=Small
Group=Row2
Hidden=1
LeftMouseUpAction=["#Url2#"]
X=278
Y=(#Rows#>=2?271:0)
StringAlign=Right
Text=#Left2#

[Row2Bar]
Meter=Shape
Group=Row2
Hidden=1
X=22
Y=(#Rows#>=2?288:0)
DynamicVariables=1
Shape=Rectangle 0.5,2.5,255,7,3 | Fill Color 0,0,0,120 | StrokeWidth 1 | Stroke Color #Gold#,120
Shape2=Rectangle 2,4,(#Pct2#=0?0:Max(4,252*#Pct2#/100)),4,2 | Fill Color #Color2#,#Dim# | StrokeWidth 0

[Row3Name]
Meter=String
MeterStyle=Strong
Group=Row3
Hidden=1
LeftMouseUpAction=["#Url3#"]
X=22
Y=(#Rows#>=3?310:0)
Text=#Name3#

[Row3Time]
Meter=String
MeterStyle=Number
Group=Row3
Hidden=1
LeftMouseUpAction=["#Url3#"]
X=278
Y=(#Rows#>=3?310:0)
StringAlign=Right
Text=#Time3#

[Row3Note]
Meter=String
MeterStyle=Small
Group=Row3
Hidden=1
LeftMouseUpAction=["#Url3#"]
X=22
Y=(#Rows#>=3?329:0)
Text=#Note3#

[Row3Left]
Meter=String
MeterStyle=Small
Group=Row3
Hidden=1
LeftMouseUpAction=["#Url3#"]
X=278
Y=(#Rows#>=3?329:0)
StringAlign=Right
Text=#Left3#

[Row3Bar]
Meter=Shape
Group=Row3
Hidden=1
X=22
Y=(#Rows#>=3?346:0)
DynamicVariables=1
Shape=Rectangle 0.5,2.5,255,7,3 | Fill Color 0,0,0,120 | StrokeWidth 1 | Stroke Color #Gold#,120
Shape2=Rectangle 2,4,(#Pct3#=0?0:Max(4,252*#Pct3#/100)),4,2 | Fill Color #Color3#,#Dim# | StrokeWidth 0

[Row4Name]
Meter=String
MeterStyle=Strong
Group=Row4
Hidden=1
LeftMouseUpAction=["#Url4#"]
X=22
Y=(#Rows#>=4?368:0)
Text=#Name4#

[Row4Time]
Meter=String
MeterStyle=Number
Group=Row4
Hidden=1
LeftMouseUpAction=["#Url4#"]
X=278
Y=(#Rows#>=4?368:0)
StringAlign=Right
Text=#Time4#

[Row4Note]
Meter=String
MeterStyle=Small
Group=Row4
Hidden=1
LeftMouseUpAction=["#Url4#"]
X=22
Y=(#Rows#>=4?387:0)
Text=#Note4#

[Row4Left]
Meter=String
MeterStyle=Small
Group=Row4
Hidden=1
LeftMouseUpAction=["#Url4#"]
X=278
Y=(#Rows#>=4?387:0)
StringAlign=Right
Text=#Left4#

[Row4Bar]
Meter=Shape
Group=Row4
Hidden=1
X=22
Y=(#Rows#>=4?404:0)
DynamicVariables=1
Shape=Rectangle 0.5,2.5,255,7,3 | Fill Color 0,0,0,120 | StrokeWidth 1 | Stroke Color #Gold#,120
Shape2=Rectangle 2,4,(#Pct4#=0?0:Max(4,252*#Pct4#/100)),4,2 | Fill Color #Color4#,#Dim# | StrokeWidth 0

[Row5Name]
Meter=String
MeterStyle=Strong
Group=Row5
Hidden=1
LeftMouseUpAction=["#Url5#"]
X=22
Y=(#Rows#>=5?426:0)
Text=#Name5#

[Row5Time]
Meter=String
MeterStyle=Number
Group=Row5
Hidden=1
LeftMouseUpAction=["#Url5#"]
X=278
Y=(#Rows#>=5?426:0)
StringAlign=Right
Text=#Time5#

[Row5Note]
Meter=String
MeterStyle=Small
Group=Row5
Hidden=1
LeftMouseUpAction=["#Url5#"]
X=22
Y=(#Rows#>=5?445:0)
Text=#Note5#

[Row5Left]
Meter=String
MeterStyle=Small
Group=Row5
Hidden=1
LeftMouseUpAction=["#Url5#"]
X=278
Y=(#Rows#>=5?445:0)
StringAlign=Right
Text=#Left5#

[Row5Bar]
Meter=Shape
Group=Row5
Hidden=1
X=22
Y=(#Rows#>=5?462:0)
DynamicVariables=1
Shape=Rectangle 0.5,2.5,255,7,3 | Fill Color 0,0,0,120 | StrokeWidth 1 | Stroke Color #Gold#,120
Shape2=Rectangle 2,4,(#Pct5#=0?0:Max(4,252*#Pct5#/100)),4,2 | Fill Color #Color5#,#Dim# | StrokeWidth 0
