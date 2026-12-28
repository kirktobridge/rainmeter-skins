[Variables]
Text=236,222,188
Muted=171,150,112
Gold=212,170,88
Good=158,186,104
Warn=242,160,58
Bad=236,84,44
Art=#@#Themes\Middle-earth\
StatusConnecting=Gazing into the palant[\xED]r
StatusOk=The Golden Wood is at peace
StatusWarn=The wizard grows weary
StatusBad=Fly, you fools!
StatusFull=You shall not pass!
StatusUnreachable=The Mirror shows nothing
; set by daylight.lua: two scenes, how far one has faded into the other, and the daylight (0-255)
SceneA=dusk
SceneB=dusk
Blend=0
Light=0
; set by theme.lua
Lamps=8
LampsOn=0
Staff=0
Ember=0
Balrog=0
Darkness=0

[MeasureDaylight]
Measure=Script
ScriptFile=#@#daylight.lua
UpdateDivider=20

[MeasureFlicker]
Measure=Calc
Formula=Random
LowBound=80
HighBound=100
UpdateRandom=1

[Body]
FontFace=Almendra
FontSize=10
FontColor=#Muted#,#Dim#
AntiAlias=1
DynamicVariables=1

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

[LampArt]
Meter=Image
ImageName=#Art#lamps#Lamps#.png
X=0
Y=0
ImageAlpha=(#LampsOn#*(255-#Light#)/255)
DynamicVariables=1

[LampArtDay]
Meter=Image
ImageName=#Art#lamps#Lamps#-day.png
X=0
Y=0
ImageAlpha=(#LampsOn#*#Light#/255)
DynamicVariables=1

[StaffArt]
Meter=Image
ImageName=#Art#staff.png
X=0
Y=0
ImageAlpha=(#Staff#*[MeasureFlicker]/100*(255-#Light#)/255)
DynamicVariables=1

[StaffArtDay]
Meter=Image
ImageName=#Art#staff-day.png
X=0
Y=0
ImageAlpha=(#Staff#*[MeasureFlicker]/100*#Light#/255)
DynamicVariables=1

[EmberArt]
Meter=Image
ImageName=#Art#ember.png
X=0
Y=0
ImageAlpha=(#Ember#*[MeasureFlicker]/100)
DynamicVariables=1

[BalrogArt]
Meter=Image
ImageName=#Art#balrog.png
X=0
Y=0
ImageAlpha=(#Balrog#*[MeasureFlicker]/100*(255-#Light#)/255)
DynamicVariables=1

[BalrogArtDay]
Meter=Image
ImageName=#Art#balrog-day.png
X=0
Y=0
ImageAlpha=(#Balrog#*[MeasureFlicker]/100*#Light#/255)
DynamicVariables=1

[DarknessArt]
Meter=Image
ImageName=#Art#darkness.png
X=0
Y=0
ImageAlpha=#Darkness#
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
Y=46
StringAlign=Center
Text=Claude
FontFace=Uncial Antiqua
FontSize=32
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

[Checked]
Meter=String
MeterStyle=Number
X=150
Y=161
StringAlign=Center
Text=#Checked#
FontSize=8
FontColor=#CheckedColor#

[Row1Name]
Meter=String
MeterStyle=Strong
Group=Row1
X=22
Y=194
Text=#Name1#

[Row1Pct]
Meter=String
MeterStyle=Number
Group=Row1
X=278
Y=194
StringAlign=Right
Text=#Pct1#%

[Row1Bar]
Meter=Shape
Group=Row1
X=22
Y=213
DynamicVariables=1
Shape=Rectangle 0.5,2.5,255,7,3 | Fill Color 0,0,0,120 | StrokeWidth 1 | Stroke Color #Gold#,120
Shape2=Rectangle 2,4,(#Pct1#=0?0:Max(4,252*Min(#Pct1#,100)/100)),4,2 | Fill Color #Color1#,#Dim# | StrokeWidth 0
Shape3=Rectangle (3+250*Max(#Mark1#,0)/100-2.5),3.5,5,5 | Rotate 45 | Fill Color 255,226,140,(#Mark1#<0?0:#Dim#) | StrokeWidth 1 | Stroke Color 90,50,10,(#Mark1#<0?0:#Dim#)

[Row1Note]
Meter=String
MeterStyle=Number
Group=Row1
X=22
Y=227
Text=#Note1#
FontSize=8
FontColor=#Muted#,#Dim#

[Row2Name]
Meter=String
MeterStyle=Strong
Group=Row2
Hidden=1
X=22
Y=(#Rows#>=2?252:0)
Text=#Name2#

[Row2Pct]
Meter=String
MeterStyle=Number
Group=Row2
Hidden=1
X=278
Y=(#Rows#>=2?252:0)
StringAlign=Right
Text=#Pct2#%

[Row2Bar]
Meter=Shape
Group=Row2
Hidden=1
X=22
Y=(#Rows#>=2?271:0)
DynamicVariables=1
Shape=Rectangle 0.5,2.5,255,7,3 | Fill Color 0,0,0,120 | StrokeWidth 1 | Stroke Color #Gold#,120
Shape2=Rectangle 2,4,(#Pct2#=0?0:Max(4,252*Min(#Pct2#,100)/100)),4,2 | Fill Color #Color2#,#Dim# | StrokeWidth 0
Shape3=Rectangle (3+250*Max(#Mark2#,0)/100-2.5),3.5,5,5 | Rotate 45 | Fill Color 255,226,140,(#Mark2#<0?0:#Dim#) | StrokeWidth 1 | Stroke Color 90,50,10,(#Mark2#<0?0:#Dim#)

[Row2Note]
Meter=String
MeterStyle=Number
Group=Row2
Hidden=1
X=22
Y=(#Rows#>=2?285:0)
Text=#Note2#
FontSize=8
FontColor=#Muted#,#Dim#

[Row3Name]
Meter=String
MeterStyle=Strong
Group=Row3
Hidden=1
X=22
Y=(#Rows#>=3?310:0)
Text=#Name3#

[Row3Pct]
Meter=String
MeterStyle=Number
Group=Row3
Hidden=1
X=278
Y=(#Rows#>=3?310:0)
StringAlign=Right
Text=#Pct3#%

[Row3Bar]
Meter=Shape
Group=Row3
Hidden=1
X=22
Y=(#Rows#>=3?329:0)
DynamicVariables=1
Shape=Rectangle 0.5,2.5,255,7,3 | Fill Color 0,0,0,120 | StrokeWidth 1 | Stroke Color #Gold#,120
Shape2=Rectangle 2,4,(#Pct3#=0?0:Max(4,252*Min(#Pct3#,100)/100)),4,2 | Fill Color #Color3#,#Dim# | StrokeWidth 0
Shape3=Rectangle (3+250*Max(#Mark3#,0)/100-2.5),3.5,5,5 | Rotate 45 | Fill Color 255,226,140,(#Mark3#<0?0:#Dim#) | StrokeWidth 1 | Stroke Color 90,50,10,(#Mark3#<0?0:#Dim#)

[Row3Note]
Meter=String
MeterStyle=Number
Group=Row3
Hidden=1
X=22
Y=(#Rows#>=3?343:0)
Text=#Note3#
FontSize=8
FontColor=#Muted#,#Dim#

[Row4Name]
Meter=String
MeterStyle=Strong
Group=Row4
Hidden=1
X=22
Y=(#Rows#>=4?368:0)
Text=#Name4#

[Row4Pct]
Meter=String
MeterStyle=Number
Group=Row4
Hidden=1
X=278
Y=(#Rows#>=4?368:0)
StringAlign=Right
Text=#Pct4#%

[Row4Bar]
Meter=Shape
Group=Row4
Hidden=1
X=22
Y=(#Rows#>=4?387:0)
DynamicVariables=1
Shape=Rectangle 0.5,2.5,255,7,3 | Fill Color 0,0,0,120 | StrokeWidth 1 | Stroke Color #Gold#,120
Shape2=Rectangle 2,4,(#Pct4#=0?0:Max(4,252*Min(#Pct4#,100)/100)),4,2 | Fill Color #Color4#,#Dim# | StrokeWidth 0
Shape3=Rectangle (3+250*Max(#Mark4#,0)/100-2.5),3.5,5,5 | Rotate 45 | Fill Color 255,226,140,(#Mark4#<0?0:#Dim#) | StrokeWidth 1 | Stroke Color 90,50,10,(#Mark4#<0?0:#Dim#)

[Row4Note]
Meter=String
MeterStyle=Number
Group=Row4
Hidden=1
X=22
Y=(#Rows#>=4?401:0)
Text=#Note4#
FontSize=8
FontColor=#Muted#,#Dim#
