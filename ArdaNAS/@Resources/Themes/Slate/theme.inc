[Variables]
Title=NAS
Text=235,238,242
Muted=150,158,170
Good=88,196,140
Warn=240,180,70
Bad=238,95,90
StatusConnecting=CONNECTING
StatusOk=ONLINE
; {detail} is replaced with the cause
StatusWarn=CHECK: {detail}
StatusBad={detail}
StatusUnreachable=UNREACHABLE

[Label]
FontFace=Segoe UI
FontSize=9
FontColor=#Muted#,#Dim#
AntiAlias=1
DynamicVariables=1

[Value]
FontFace=Segoe UI Semibold
FontSize=10
FontColor=#Text#,#Dim#
StringAlign=Right
AntiAlias=1
DynamicVariables=1

[Bar]
Meter=Shape
X=16
DynamicVariables=1

[Back]
Meter=Shape
Shape=Rectangle 0,0,280,466,10 | Fill Color 20,23,28,225 | Stroke Color 255,255,255,25

[Dot]
Meter=Shape
Shape=Ellipse 22,26,5 | Fill Color #StatusColor# | StrokeWidth 0
DynamicVariables=1

[Title]
Meter=String
X=34
Y=13
FontFace=Segoe UI Semibold
FontSize=13
FontColor=#Text#
AntiAlias=1
Text=#Title#

[Status]
Meter=String
MeterStyle=Value
X=264
Y=17
FontColor=#StatusColor#
Text=#Status#

[UptimeL]
Meter=String
MeterStyle=Label
X=16
Y=48
Text=Uptime

[UptimeV]
Meter=String
MeterStyle=Value
X=264
Y=47
Text=#Uptime#

[CpuL]
Meter=String
MeterStyle=Label
X=16
Y=74
Text=CPU  (load #Load#)

[CpuV]
Meter=String
MeterStyle=Value
X=264
Y=73
Text=#Cpu#%

[CpuBar]
MeterStyle=Bar
Meter=Shape
Y=95
Shape=Rectangle 0,0,248,6,3 | Fill Color 255,255,255,28 | StrokeWidth 0
Shape2=Rectangle 0,0,(Max(6,248*#Cpu#/100)),6,3 | Fill Color #CpuColor#,#Dim# | StrokeWidth 0

[CpuGraph]
Meter=Line
MeasureName=MeasureCpu
X=16
Y=105
W=248
H=24
LineColor=#Good#,150
AntiAlias=1
UpdateDivider=-1

[RamL]
Meter=String
MeterStyle=Label
X=16
Y=136
Text=RAM

[RamV]
Meter=String
MeterStyle=Value
X=264
Y=135
Text=#Ram#%

[RamBar]
MeterStyle=Bar
Meter=Shape
Y=157
Shape=Rectangle 0,0,248,6,3 | Fill Color 255,255,255,28 | StrokeWidth 0
Shape2=Rectangle 0,0,(Max(6,248*#Ram#/100)),6,3 | Fill Color #RamColor#,#Dim# | StrokeWidth 0

[RamT]
Meter=String
MeterStyle=Label
X=16
Y=165
FontSize=8
Text=#RamText#

[PoolL]
Meter=String
MeterStyle=Label
X=16
Y=188
Text=#Pool# pool

[PoolV]
Meter=String
MeterStyle=Value
X=264
Y=187
Text=#PoolPct#%

[PoolBar]
MeterStyle=Bar
Meter=Shape
Y=209
Shape=Rectangle 0,0,248,6,3 | Fill Color 255,255,255,28 | StrokeWidth 0
Shape2=Rectangle 0,0,(Max(6,248*#PoolPct#/100)),6,3 | Fill Color #PoolColor#,#Dim# | StrokeWidth 0

[PoolT]
Meter=String
MeterStyle=Label
X=16
Y=217
FontSize=8
Text=#PoolText#

[BackupT]
Meter=String
MeterStyle=Label
X=16
Y=232
FontSize=8
FontColor=#BackupColor#,#Dim#
Text=#BackupText#

[NetL]
Meter=String
MeterStyle=Label
X=16
Y=256
Text=Network

[NetV]
Meter=String
MeterStyle=Value
X=264
Y=255
Text=[\x2193] #NetDown#   [\x2191] #NetUp#

[JobL]
Meter=String
MeterStyle=Label
X=16
Y=280
Text=Jobs

[JobV]
Meter=String
MeterStyle=Value
X=264
Y=279
W=200
H=18
ClipString=1
Text=#JobText#

[T0V]
Meter=String
MeterStyle=Value
X=47
Y=312
FontSize=13
StringAlign=Center
FontColor=#CpuTempColor#,#Dim#
Text=#CpuTemp#[\xB0]C

[T0L]
Meter=String
MeterStyle=Label
X=47
Y=337
FontSize=8
StringAlign=Center
Text=CPU

[T1V]
Meter=String
MeterStyle=Value
X=109
Y=312
FontSize=13
StringAlign=Center
FontColor=#DiskColor1#,#Dim#
Text=#DiskTemp1#[\xB0]C

[T1L]
Meter=String
MeterStyle=Label
X=109
Y=337
FontSize=8
StringAlign=Center
Text=#Disk1#

[T2V]
Meter=String
MeterStyle=Value
X=171
Y=312
FontSize=13
StringAlign=Center
FontColor=#DiskColor2#,#Dim#
Text=#DiskTemp2#[\xB0]C

[T2L]
Meter=String
MeterStyle=Label
X=171
Y=337
FontSize=8
StringAlign=Center
Text=#Disk2#

[T3V]
Meter=String
MeterStyle=Value
X=233
Y=312
FontSize=13
StringAlign=Center
FontColor=#DiskColor3#,#Dim#
Text=#DiskTemp3#[\xB0]C

[T3L]
Meter=String
MeterStyle=Label
X=233
Y=337
FontSize=8
StringAlign=Center
Text=#Disk3#

[PlanT]
Meter=String
MeterStyle=Value
X=16
Y=366
StringAlign=Left
Text=Scheduled

[Next1L]
Meter=String
MeterStyle=Label
X=16
Y=388
StringAlign=Left
Text=#Next1#

[Next1V]
Meter=String
MeterStyle=Label
X=264
Y=388
StringAlign=Right
Text=#NextTime1#

[Next2L]
Meter=String
MeterStyle=Label
X=16
Y=405
StringAlign=Left
Text=#Next2#

[Next2V]
Meter=String
MeterStyle=Label
X=264
Y=405
StringAlign=Right
Text=#NextTime2#

[Next3L]
Meter=String
MeterStyle=Label
X=16
Y=422
StringAlign=Left
Text=#Next3#

[Next3V]
Meter=String
MeterStyle=Label
X=264
Y=422
StringAlign=Right
Text=#NextTime3#

[Next4L]
Meter=String
MeterStyle=Label
X=16
Y=439
StringAlign=Left
Text=#Next4#

[Next4V]
Meter=String
MeterStyle=Label
X=264
Y=439
StringAlign=Right
Text=#NextTime4#
