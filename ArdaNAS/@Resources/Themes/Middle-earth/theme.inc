[Variables]
Title=Arda
Text=236,222,188
Muted=171,150,112
Gold=212,170,88
Good=158,186,104
Warn=242,160,58
Bad=236,84,44
Art=#@#Themes\Middle-earth\
StatusConnecting=Gazing into the palant[\xED]r
StatusOk=All is quiet in Middle-earth
StatusWarn=A shadow stirs in the East
StatusBad=The beacons are lit!
StatusUnreachable=Darkness has fallen
; set by daylight.lua: two scenes, how far one has faded into the other, and the daylight (0-255)
SceneA=dusk
SceneB=dusk
Blend=0
Light=0
; set by theme.lua
FirstBeacon=0
OtherBeacons=0
Darkness=0
Quest=
QuestColor=#Text#
Road=0
Writing=0

[MeasureDaylight]
Measure=Script
ScriptFile=#@#daylight.lua
UpdateDivider=20

[MeasureFlicker]
Measure=Calc
Formula=Random
LowBound=70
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

[BeaconFirst]
Meter=Image
ImageName=#Art#beacon-first.png
X=0
Y=0
ImageAlpha=(#FirstBeacon#*[MeasureFlicker]/100*(255-#Light#)/255)
DynamicVariables=1

[BeaconFirstDay]
Meter=Image
ImageName=#Art#beacon-first-day.png
X=0
Y=0
ImageAlpha=(#FirstBeacon#*[MeasureFlicker]/100*#Light#/255)
DynamicVariables=1

[BeaconRest]
Meter=Image
ImageName=#Art#beacon-rest.png
X=0
Y=0
ImageAlpha=(#OtherBeacons#*[MeasureFlicker]/100*(255-#Light#)/255)
DynamicVariables=1

[BeaconRestDay]
Meter=Image
ImageName=#Art#beacon-rest-day.png
X=0
Y=0
ImageAlpha=(#OtherBeacons#*[MeasureFlicker]/100*#Light#/255)
DynamicVariables=1

[Dark]
Meter=Image
ImageName=#Art#darkness.png
X=0
Y=0
ImageAlpha=#Darkness#
DynamicVariables=1

; clear at the top, so the scene shows through
[Panel]
Meter=Image
ImageName=#Art#panel.png
X=0
Y=0

[Title]
Meter=String
MeterStyle=Strong
X=150
Y=35
StringAlign=Center
Text=#Title#
FontFace=Uncial Antiqua
FontWeight=400
FontSize=45
FontColor=#Text#
StringEffect=Shadow
FontEffectColor=0,0,0,200

[Status]
Meter=String
MeterStyle=Strong
X=150
Y=139
StringAlign=Center
Text=#Status#
FontSize=13
FontColor=#StatusColor#

[Detail]
Meter=String
MeterStyle=Number
X=150
Y=160
StringAlign=Center
Text=#StatusDetail#
FontColor=#Text#

[Quest]
Meter=String
MeterStyle=Body
X=150
Y=177
W=264
H=16
ClipString=1
StringAlign=Center
Text=#Quest#
FontColor=#QuestColor#,#Dim#

[Road]
Meter=Shape
Y=197
DynamicVariables=1
Shape=Line 28,4,272,4 | StrokeWidth 1 | Stroke Color #Muted#,110 | StrokeDashes 3,2
Shape2=Line 28,4,(28+244*#Road#),4 | StrokeWidth 2 | Stroke Color #Gold#,#Dim#
Shape3=Ellipse 28.0,4,2 | Fill Color 30,24,18 | StrokeWidth 1 | Stroke Color #Gold#,#Dim#
Shape4=Ellipse 36.0,4,2 | Fill Color 30,24,18 | StrokeWidth 1 | Stroke Color #Gold#,#Dim#
Shape5=Ellipse 63.8,4,2 | Fill Color 30,24,18 | StrokeWidth 1 | Stroke Color #Gold#,#Dim#
Shape6=Ellipse 176.5,4,2 | Fill Color 30,24,18 | StrokeWidth 1 | Stroke Color #Gold#,#Dim#
Shape7=Ellipse 181.8,4,2 | Fill Color 30,24,18 | StrokeWidth 1 | Stroke Color #Gold#,#Dim#
Shape8=Ellipse 257.4,4,2 | Fill Color 30,24,18 | StrokeWidth 1 | Stroke Color #Gold#,#Dim#
Shape9=Ellipse 272.0,4,2 | Fill Color 30,24,18 | StrokeWidth 1 | Stroke Color #Gold#,#Dim#
Shape10=Ellipse (28+244*#Road#),4,4 | Fill Color 255,226,140,#Dim# | StrokeWidth 1 | Stroke Color 90,50,10

[RoadA]
Meter=String
MeterStyle=Body
X=22
Y=207
StringAlign=Left
Text=Hobbiton
FontSize=8

[RoadB]
Meter=String
MeterStyle=Body
X=278
Y=207
StringAlign=Right
Text=Mount Doom
FontSize=8

[Uptime]
Meter=String
MeterStyle=Number
X=150
Y=205
StringAlign=Center
Text=#Uptime#
FontSize=10

[RingArc]
Meter=Roundline
MeasureName=MeasureCpu
X=14
Y=240
W=100
H=100
StartAngle=(Rad(-90))
RotationAngle=(Rad(360))
LineStart=41
LineLength=44
Solid=1
LineColor=#CpuColor#,#Dim#
AntiAlias=1
DynamicVariables=1

[Ring]
Meter=Image
ImageName=#Art#ring.png
X=14
Y=240
ImageAlpha=#Dim#
DynamicVariables=1

[RingWriting]
Meter=Image
ImageName=#Art#ring-writing.png
X=14
Y=240
ImageAlpha=#Writing#
DynamicVariables=1

[CpuV]
Meter=String
MeterStyle=Number
X=64
Y=290
StringAlign=CenterCenter
Text=#Cpu#%
FontSize=14

[CpuL]
Meter=String
MeterStyle=Body
X=64
Y=336
StringAlign=Center
Text=The One Ring
FontSize=8

[RamL]
Meter=String
MeterStyle=Strong
X=128
Y=242
StringAlign=Left
Text=RAM

[RamV]
Meter=String
MeterStyle=Number
X=278
Y=242
StringAlign=Right
Text=#Ram#%

[RamBar]
Meter=Shape
X=128
Y=263
DynamicVariables=1
Shape=Rectangle 0.5,0.5,149,7,3 | Fill Color 0,0,0,120 | StrokeWidth 1 | Stroke Color #Gold#,120
Shape2=Rectangle 2,2,(Max(4,146*#Ram#/100)),4,2 | Fill Color #RamColor#,#Dim# | StrokeWidth 0

[RamS]
Meter=String
MeterStyle=Number
X=128
Y=273
StringAlign=Left
Text=#RamText#
FontSize=8
FontColor=#Muted#,#Dim#

[PoolL]
Meter=String
MeterStyle=Strong
X=128
Y=299
StringAlign=Left
Text=Storage

[PoolV]
Meter=String
MeterStyle=Number
X=278
Y=299
StringAlign=Right
Text=#PoolPct#%

[PoolBar]
Meter=Shape
X=128
Y=320
DynamicVariables=1
Shape=Rectangle 0.5,0.5,149,7,3 | Fill Color 0,0,0,120 | StrokeWidth 1 | Stroke Color #Gold#,120
Shape2=Rectangle 2,2,(Max(4,146*#PoolPct#/100)),4,2 | Fill Color #PoolColor#,#Dim# | StrokeWidth 0

[PoolS]
Meter=String
MeterStyle=Number
X=128
Y=327
StringAlign=Left
Text=#Pool# pool #PoolText#
FontSize=8
FontColor=#Muted#,#Dim#

[BackupS]
Meter=String
MeterStyle=Number
X=128
Y=338
StringAlign=Left
Text=#BackupText#
FontSize=8
FontColor=#BackupColor#,#Dim#

[NetL]
Meter=String
MeterStyle=Strong
X=22
Y=364
StringAlign=Left
Text=Network

[NetV]
Meter=String
MeterStyle=Number
X=278
Y=365
StringAlign=Right
Text=[\x2193] #NetDown#   [\x2191] #NetUp#
FontColor=#Text#,#Dim#

[FireT]
Meter=String
MeterStyle=Strong
X=150
Y=395
StringAlign=Center
Text=Fires of Mount Doom

[T0V]
Meter=String
MeterStyle=Number
X=52
Y=414
StringAlign=Center
Text=#CpuTemp#[\xB0]
FontSize=15
FontColor=#CpuTempColor#,#Dim#

[T0L]
Meter=String
MeterStyle=Body
X=52
Y=439
StringAlign=Center
Text=CPU
FontSize=8

[T1V]
Meter=String
MeterStyle=Number
X=117
Y=414
StringAlign=Center
Text=#DiskTemp1#[\xB0]
FontSize=15
FontColor=#DiskColor1#,#Dim#

[T1L]
Meter=String
MeterStyle=Body
X=117
Y=439
StringAlign=Center
Text=#Disk1#
FontSize=8

[T2V]
Meter=String
MeterStyle=Number
X=182
Y=414
StringAlign=Center
Text=#DiskTemp2#[\xB0]
FontSize=15
FontColor=#DiskColor2#,#Dim#

[T2L]
Meter=String
MeterStyle=Body
X=182
Y=439
StringAlign=Center
Text=#Disk2#
FontSize=8

[T3V]
Meter=String
MeterStyle=Number
X=247
Y=414
StringAlign=Center
Text=#DiskTemp3#[\xB0]
FontSize=15
FontColor=#DiskColor3#,#Dim#

[T3L]
Meter=String
MeterStyle=Body
X=247
Y=439
StringAlign=Center
Text=#Disk3#
FontSize=8

[PlanT]
Meter=String
MeterStyle=Strong
X=150
Y=470
StringAlign=Center
Text=Errands to come

[Next1L]
Meter=String
MeterStyle=Number
X=22
Y=492
StringAlign=Left
Text=#Next1#
FontSize=9

[Next1V]
Meter=String
MeterStyle=Number
X=278
Y=492
StringAlign=Right
Text=#NextTime1#
FontSize=9

[Next2L]
Meter=String
MeterStyle=Number
X=22
Y=508
StringAlign=Left
Text=#Next2#
FontSize=9

[Next2V]
Meter=String
MeterStyle=Number
X=278
Y=508
StringAlign=Right
Text=#NextTime2#
FontSize=9

[Next3L]
Meter=String
MeterStyle=Number
X=22
Y=524
StringAlign=Left
Text=#Next3#
FontSize=9

[Next3V]
Meter=String
MeterStyle=Number
X=278
Y=524
StringAlign=Right
Text=#NextTime3#
FontSize=9

[Next4L]
Meter=String
MeterStyle=Number
X=22
Y=540
StringAlign=Left
Text=#Next4#
FontSize=9

[Next4V]
Meter=String
MeterStyle=Number
X=278
Y=540
StringAlign=Right
Text=#NextTime4#
FontSize=9
