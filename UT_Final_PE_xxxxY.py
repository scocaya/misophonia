#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2021.2.3),
    on March 15, 2022, at 11:15
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

from __future__ import absolute_import, division

from psychopy import locale_setup
from psychopy import prefs
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors
from psychopy.constants import (NOT_STARTED, STARTED, PLAYING, PAUSED,
                                STOPPED, FINISHED, PRESSED, RELEASED, FOREVER)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard

import psychopy
psychopy.prefs.hardware['audioLib'] = ['PTB']
psychopy.prefs.hardware['audioSampleRate'] = 44100

import psychtoolbox as ptb

#Import Netstation library
from egi_pynetstation.NetStation import NetStation

#IP address of NetStation - CHANGE THIS TO MATCH THE IP ADDRESS OF YOUR NETSTATION
IP_ns = '10.10.10.42'

#IP address of amplifier (if using 300
#series, this is the same as the IP address of
#NetStation. If using newer series, the amplifier
#has its own IP address)
IP_amp = '10.10.10.51'

#Port configured for ECI in NetStation - CHANGE THIS IF NEEDED
port_ns = 55513

#Start recording and send trigger to show this
eci_client = NetStation(IP_ns, port_ns)
eci_client.connect(ntp_ip = IP_amp)
eci_client.begin_rec()
eci_client.send_event(event_type = 'STRT', label='STRT')

# Ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
os.chdir(_thisDir)

# Store info about the experiment session
psychopyVersion = '2021.2.3'
expName = 'PE_xxxxY'  # from the Builder filename that created this script
expInfo = {'participant': '', 'session': '001'}
dlg = gui.DlgFromDict(dictionary=expInfo, sortKeys=False, title=expName)
if dlg.OK == False:
    core.quit()  # user pressed cancel
expInfo['date'] = data.getDateStr()  # add a simple timestamp
expInfo['expName'] = expName
expInfo['psychopyVersion'] = psychopyVersion

# Data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
filename = _thisDir + os.sep + u'data/%s_%s_%s' % (expInfo['participant'], expName, expInfo['date'])

# An ExperimentHandler isn't essential but helps with data saving
thisExp = data.ExperimentHandler(name=expName, version='',
    extraInfo=expInfo, runtimeInfo=None,
    originPath='E:\\Psychopy_USB\\PE_xxxxY.py',
    savePickle=True, saveWideText=True,
    dataFileName=filename)
# save a log file for detail verbose info
logFile = logging.LogFile(filename+'.log', level=logging.EXP)
logging.console.setLevel(logging.WARNING)  # this outputs to the screen, not a file

endExpNow = False  # flag for 'escape' or other condition => quit the exp
frameTolerance = 0.001  # how close to onset before 'same' frame

# Start Code - component code to be run after the window creation

# Setup the Window
win = visual.Window(
    size=(1024, 768), fullscr=True, screen=0, 
    winType='pyglet', allowGUI=False, allowStencil=False,
    monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
    blendMode='avg', useFBO=True, 
    units='height')
# store frame rate of monitor if we can measure it
expInfo['frameRate'] = win.getActualFrameRate()
if expInfo['frameRate'] != None:
    frameDur = 1.0 / round(expInfo['frameRate'])
else:
    frameDur = 1.0 / 60.0  # could not measure, so guess

# Setup eyetracking
ioDevice = ioConfig = ioSession = ioServer = eyetracker = None

# create a default keyboard (e.g. to check for escape)
defaultKeyboard = keyboard.Keyboard()

# Initialize components for Routine "Welcom"
WelcomClock = core.Clock()
Welcome = visual.TextStim(win=win, name='Welcome',
    text="Welcome!\n\nThis session consists of five blocks. \n\nIn each block, you are required to pay attention to sound stimuli. \n\nPlease always keep your eyes fixed on the cross during the test. \n\nThere will be scheduled breaks throughout the experiment, but please do not take a break unless instructed.\n\nIf you're ready, please press the 'space' key to start.",
    font='Open Sans',
    pos=(0, 0), height=0.04, wrapWidth=None, ori=0.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=0.0);
Start = keyboard.Keyboard()

# Initialize components for Routine "TriadSTD1"
TriadSTD1Clock = core.Clock()
import random
import pandas as pd

# import sequenceExcel
setupFilename = "soundsequence_xxxxY.xlsx"
pdSetupFile = pd.read_excel(setupFilename)

# define the sequence of sound
std1_sequences = ['std_xxxxY.wav']*21

# define a random list of time range Fixation cross duration 
std1_lists = random.sample(range(1300, 1500), 21)

# get the list of fixation cross duration
std1_temlists = []
for std1_list in std1_lists:
    std1_temlists.append(std1_list / 1000 + 1.26)
    
std1_duration_lists = std1_temlists


SoundSTD1 = sound.Sound('A', secs=1.26, sampleRate=44100, stereo=True, hamming=True,
    name='SoundSTD1')
SoundSTD1.setVolume(1.0)
FixCrossSTD1 = visual.ShapeStim(
    win=win, name='FixCrossSTD1', vertices='cross',
    size=(0.05, 0.05),
    ori=0.0, pos=(0, 0),
    lineWidth=0.5,     colorSpace='rgb',  lineColor='white', fillColor='white',
    opacity=None, depth=-2.0, interpolate=True)

# Initialize components for Routine "Block1"
Block1Clock = core.Clock()


# define list of sounds:
n1 = random.randint(1,100)
b1_sequences = pdSetupFile[n1].tolist()

# define a random list of time range Fixation cross duration 
b1_lists = random.sample(range(1300, 1500), 104)

# get the list of fixation cross duration
b1_temlists = []
for b1_list in b1_lists:
    b1_temlists.append(b1_list / 1000 + 1.26)

b1_duration_lists = b1_temlists

SoundB1 = sound.Sound('A', secs=1.26, sampleRate=44100, stereo=True, hamming=True,
    name='SoundB1')
SoundB1.setVolume(1.0)
FixCrossB1 = visual.ShapeStim(
    win=win, name='FixCrossB1', vertices='cross',
    size=(0.05, 0.05),
    ori=0.0, pos=(0, 0),
    lineWidth=0.5,     colorSpace='rgb',  lineColor='white', fillColor='white',
    opacity=None, depth=-2.0, interpolate=True)

# Initialize components for Routine "TrialSTD2"
TrialSTD2Clock = core.Clock()

# define a random list of time range Fixation cross duration 
std2_lists = random.sample(range(1300, 1500), 21)

# define the sequence of sound
std2_sequences = ['std_xxxxY.wav']*21

# get the list of fixation cross duration
std2_temlists = []
for std2_list in std2_lists:
    std2_temlists.append(std2_list / 1000 + 1.26)
std2_duration_lists = std2_temlists

SoundSTD2 = sound.Sound('A', secs=1.26, sampleRate=44100, stereo=True, hamming=True,
    name='SoundSTD2')
SoundSTD2.setVolume(1.0)
FixCrossSTD2 = visual.ShapeStim(
    win=win, name='FixCrossSTD2', vertices='cross',
    size=(0.05, 0.05),
    ori=0.0, pos=(0, 0),
    lineWidth=0.5,     colorSpace='rgb',  lineColor='white', fillColor='white',
    opacity=None, depth=-2.0, interpolate=True)

# Initialize components for Routine "Block2"
Block2Clock = core.Clock()

# define list of sounds:
n2 = random.randint(1,100)
b2_sequences = pdSetupFile[n2].tolist()

# define a random list of time range Fixation cross duration 
b2_lists = random.sample(range(1300, 1500), 104)

# get the list of fixation cross duration
b2_temlists = []
for b2_list in b2_lists:
    b2_temlists.append(b2_list / 1000 + 1.26)
    
b2_duration_lists = b2_temlists

SoundB2 = sound.Sound('A', secs=1.26, sampleRate=44100, stereo=True, hamming=True,
    name='SoundB2')
SoundB2.setVolume(1.0)
FixCrossB2 = visual.ShapeStim(
    win=win, name='FixCrossB2', vertices='cross',
    size=(0.05, 0.05),
    ori=0.0, pos=(0, 0),
    lineWidth=0.5,     colorSpace='rgb',  lineColor='white', fillColor='white',
    opacity=None, depth=-2.0, interpolate=True)


# Initialize components for Routine "TrialSTD3"
TrialSTD3Clock = core.Clock()

# define a random list of time range Fixation cross duration 
std3_lists = random.sample(range(1300, 1500), 21)

# define the sequence of sound
std3_sequences = ['std_xxxxY.wav']*21

# get the list of fixation cross duration
std3_temlists = []
for std3_list in std3_lists:
    std3_temlists.append(std3_list / 1000 + 1.26)
std3_duration_lists = std3_temlists


SoundSTD3 = sound.Sound('A', secs=1.26, sampleRate=44100, stereo=True, hamming=True,
    name='SoundSTD3')
SoundSTD3.setVolume(1.0)
FixCrossSTD3 = visual.ShapeStim(
    win=win, name='FixCrossSTD3', vertices='cross',
    size=(0.05, 0.05),
    ori=0.0, pos=(0, 0),
    lineWidth=0.5,     colorSpace='rgb',  lineColor='white', fillColor='white',
    opacity=None, depth=-2.0, interpolate=True)

# Initialize components for Routine "Block3"
Block3Clock = core.Clock()

# define list of sounds:
n3 = random.randint(1,100)
b3_sequences = pdSetupFile[n3].tolist()

# define a random list of time range Fixation cross duration 
b3_lists = random.sample(range(1300, 1500), 104)

# get the list of fixation cross duration
b3_temlists = []
for b3_list in b3_lists:
    b3_temlists.append(b3_list / 1000 + 1.26)
    
b3_duration_lists = b3_temlists

SoundB3 = sound.Sound('A', secs=1.26, sampleRate=44100, stereo=True, hamming=True,
    name='SoundB3')
SoundB3.setVolume(1.0)
FixCrossB3 = visual.ShapeStim(
    win=win, name='FixCrossB3', vertices='cross',
    size=(0.05, 0.05),
    ori=0.0, pos=(0, 0),
    lineWidth=0.5,     colorSpace='rgb',  lineColor='white', fillColor='white',
    opacity=None, depth=-2.0, interpolate=True)

# Initialize components for Routine "TrialSTD4"
TrialSTD4Clock = core.Clock()

# define a random list of time range Fixation cross duration 
std4_lists = random.sample(range(1300, 1500), 21)

# define the sequence of sound
std4_sequences = ['std_xxxxY.wav']*21

# get the list of fixation cross duration
std4_temlists = []
for std4_list in std4_lists:
    std4_temlists.append(std4_list / 1000 + 1.26)
std4_duration_lists = std4_temlists


SoundSTD4 = sound.Sound('A', secs=1.26, sampleRate=44100, stereo=True, hamming=True,
    name='SoundSTD4')
SoundSTD4.setVolume(1.0)
FixCrossSTD4 = visual.ShapeStim(
    win=win, name='FixCrossSTD4', vertices='cross',
    size=(0.05, 0.05),
    ori=0.0, pos=(0, 0),
    lineWidth=0.5,     colorSpace='rgb',  lineColor='white', fillColor='white',
    opacity=None, depth=-2.0, interpolate=True)

# Initialize components for Routine "Block4"
Block4Clock = core.Clock()

# define list of sounds:
n4 = random.randint(1,100)
b4_sequences = pdSetupFile[n4].tolist()

# define a random list of time range Fixation cross duration 
b4_lists = random.sample(range(1300, 1500), 104)

# get the list of fixation cross duration
b4_temlists = []
for b4_list in b4_lists:
    b4_temlists.append(b4_list / 1000 + 1.26)
    
b4_duration_lists = b4_temlists

SoundB4 = sound.Sound('A', secs=1.26, sampleRate=44100, stereo=True, hamming=True,
    name='SoundB4')
SoundB4.setVolume(1.0)
FixCrossB4 = visual.ShapeStim(
    win=win, name='FixCrossB4', vertices='cross',
    size=(0.05, 0.05),
    ori=0.0, pos=(0, 0),
    lineWidth=0.5,     colorSpace='rgb',  lineColor='white', fillColor='white',
    opacity=None, depth=-2.0, interpolate=True)

# Initialize components for Routine "TrialSTD5"
TrialSTD5Clock = core.Clock()

# define a random list of time range Fixation cross duration 
std5_lists = random.sample(range(1300, 1500), 21)

# define the sequence of sound
std5_sequences = ['std_xxxxY.wav']*21

# get the list of fixation cross duration
std5_temlists = []
for std5_list in std5_lists:
    std5_temlists.append(std5_list / 1000 + 1.26)
std5_duration_lists = std5_temlists


SoundSTD5 = sound.Sound('A', secs=1.26, sampleRate=44100, stereo=True, hamming=True,
    name='SoundSTD5')
SoundSTD5.setVolume(1.0)
FixCrossSTD5 = visual.ShapeStim(
    win=win, name='FixCrossSTD5', vertices='cross',
    size=(0.05, 0.05),
    ori=0.0, pos=(0, 0),
    lineWidth=0.5,     colorSpace='rgb',  lineColor='white', fillColor='white',
    opacity=None, depth=-2.0, interpolate=True)

# Initialize components for Routine "Block5"
Block5Clock = core.Clock()
import random
# define list of sounds:
n5 = random.randint(1,100)
b5_sequences = pdSetupFile[n5].tolist()

# define a random list of time range Fixation cross duration 
b5_lists = random.sample(range(1300, 1500), 104)

# get the list of fixation cross duration
b5_temlists = []
for b5_list in b5_lists:
    b5_temlists.append(b5_list / 1000 + 1.26)
    
b5_duration_lists = b5_temlists

SoundB5 = sound.Sound('A', secs=1.26, sampleRate=44100, stereo=True, hamming=True,
    name='SoundB5')
SoundB5.setVolume(1.0)
FixCrossB5 = visual.ShapeStim(
    win=win, name='FixCrossB5', vertices='cross',
    size=(0.05, 0.05),
    ori=0.0, pos=(0, 0),
    lineWidth=0.5,     colorSpace='rgb',  lineColor='white', fillColor='white',
    opacity=None, depth=-2.0, interpolate=True)

# Initialize components for Routine "TrialRest"
TrialRestClock = core.Clock()
TextRest = visual.TextStim(win=win, name='TextRest',
    text="Great! You can take a little break now.\n\nIf you're ready, please press the 'space' key to continue.\n",
    font='Open Sans',
    pos=(0, 0), height=0.05, wrapWidth=None, ori=0.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=0.0);
Start_2 = keyboard.Keyboard()

# Initialize components for Routine "Finished"
FinishedClock = core.Clock()
Finish = visual.TextStim(win=win, name='Finish',
    text='Great! Thank You very much for your participation. \n\nPlease wait for the instructor.',
    font='Open Sans',
    pos=(0, 0), height=0.05, wrapWidth=None, ori=0.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=0.0);
Finishspace = keyboard.Keyboard()

# Create some handy timers
globalClock = core.Clock()  # to track the time since experiment started
routineTimer = core.CountdownTimer()  # to track time remaining of each (non-slip) routine 

# ------Prepare to start Routine "Welcom"-------
continueRoutine = True
# update component parameters for each repeat
Start.keys = []
Start.rt = []
_Start_allKeys = []
# keep track of which components have finished
WelcomComponents = [Welcome, Start]
for thisComponent in WelcomComponents:
    thisComponent.tStart = None
    thisComponent.tStop = None
    thisComponent.tStartRefresh = None
    thisComponent.tStopRefresh = None
    if hasattr(thisComponent, 'status'):
        thisComponent.status = NOT_STARTED
# reset timers
t = 0
_timeToFirstFrame = win.getFutureFlipTime(clock="now")
WelcomClock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
frameN = -1

# -------Run Routine "Welcom"-------
while continueRoutine:
    # get current time
    t = WelcomClock.getTime()
    tThisFlip = win.getFutureFlipTime(clock=WelcomClock)
    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
    # update/draw components on each frame
    
    # *Welcome* updates
    if Welcome.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
        # keep track of start time/frame for later
        Welcome.frameNStart = frameN  # exact frame index
        Welcome.tStart = t  # local t and not account for scr refresh
        Welcome.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(Welcome, 'tStartRefresh')  # time at next scr refresh
        Welcome.setAutoDraw(True)
    
    # *Start* updates
    waitOnFlip = False
    if Start.status == NOT_STARTED and tThisFlip >= 0.5-frameTolerance:
        # keep track of start time/frame for later
        Start.frameNStart = frameN  # exact frame index
        Start.tStart = t  # local t and not account for scr refresh
        Start.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(Start, 'tStartRefresh')  # time at next scr refresh
        Start.status = STARTED
        # keyboard checking is just starting
        waitOnFlip = True
        win.callOnFlip(Start.clock.reset)  # t=0 on next screen flip
        win.callOnFlip(Start.clearEvents, eventType='keyboard')  # clear events on next screen flip
    if Start.status == STARTED and not waitOnFlip:
        theseKeys = Start.getKeys(keyList=['space'], waitRelease=False)
        _Start_allKeys.extend(theseKeys)
        if len(_Start_allKeys):
            Start.keys = _Start_allKeys[-1].name  # just the last key pressed
            Start.rt = _Start_allKeys[-1].rt
            # a response ends the routine
            continueRoutine = False
    
    # check for quit (typically the Esc key)
    if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
        core.quit()
    
    # check if all components have finished
    if not continueRoutine:  # a component has requested a forced-end of Routine
        break
    continueRoutine = False  # will revert to True if at least one component still running
    for thisComponent in WelcomComponents:
        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
            continueRoutine = True
            break  # at least one component has not yet finished
    
    # refresh the screen
    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
        win.flip()

# -------Ending Routine "Welcom"-------
for thisComponent in WelcomComponents:
    if hasattr(thisComponent, "setAutoDraw"):
        thisComponent.setAutoDraw(False)

# the Routine "Welcom" was not non-slip safe, so reset the non-slip timer
routineTimer.reset()

# set up handler to look after randomisation of conditions etc
STDBlock1 = data.TrialHandler(nReps=21.0, method='random', 
    extraInfo=expInfo, originPath=-1,
    trialList=[None],
    seed=None, name='STDBlock1')
thisExp.addLoop(STDBlock1)  # add the loop to the experiment
thisSTDBlock1 = STDBlock1.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisSTDBlock1.rgb)
if thisSTDBlock1 != None:
    for paramName in thisSTDBlock1:
        exec('{} = thisSTDBlock1[paramName]'.format(paramName))

for thisSTDBlock1 in STDBlock1:
    currentLoop = STDBlock1
    # abbreviate parameter names if possible (e.g. rgb = thisSTDBlock1.rgb)
    if thisSTDBlock1 != None:
        for paramName in thisSTDBlock1:
            exec('{} = thisSTDBlock1[paramName]'.format(paramName))
    
    # ------Prepare to start Routine "TriadSTD1"-------
    continueRoutine = True
    # update component parameters for each repeat
    std1_trial_duration = std1_duration_lists.pop()
    thisExp.addData('std1_trial_duration', std1_trial_duration)
    
    
    SoundSTD1.setSound(std1_sequences[STDBlock1.thisN], secs=1.26, hamming=True)
    SoundSTD1.setVolume(1.0, log=False)
    # keep track of which components have finished
    TriadSTD1Components = [SoundSTD1, FixCrossSTD1]
    for thisComponent in TriadSTD1Components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    TriadSTD1Clock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
    frameN = -1
    
    # -------Run Routine "TriadSTD1"-------
    while continueRoutine:
        # get current time
        t = TriadSTD1Clock.getTime()
        tThisFlip = win.getFutureFlipTime(clock=TriadSTD1Clock)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
 
        # start/stop SoundSTD1
        if SoundSTD1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            SoundSTD1.frameNStart = frameN  # exact frame index
            SoundSTD1.tStart = t  # local t and not account for scr refresh
            SoundSTD1.tStartRefresh = tThisFlipGlobal  # on global time
            now = ptb.GetSecs()
            SoundSTD1.play(when=now+0.5)  # sync with win flip
            #port.setData(11)
            #win.callOnFlip(port.setData,0)
            win.callOnFlip(eci_client.send_event, event_type='TR11',label='TR11')  # Send the trigger, synced to the screen refresh

        if SoundSTD1.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > SoundSTD1.tStartRefresh + 1.26 + 0.5 -frameTolerance:
                # keep track of stop time/frame for later
                SoundSTD1.tStop = t  # not accounting for scr refresh
                SoundSTD1.frameNStop = frameN  # exact frame index
                win.timeOnFlip(SoundSTD1, 'tStopRefresh')  # time at next scr refresh
                SoundSTD1.stop()
        
        # *FixCrossSTD1* updates
        if FixCrossSTD1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            FixCrossSTD1.frameNStart = frameN  # exact frame index
            FixCrossSTD1.tStart = t  # local t and not account for scr refresh
            FixCrossSTD1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(FixCrossSTD1, 'tStartRefresh')  # time at next scr refresh
            FixCrossSTD1.setAutoDraw(True)
        if FixCrossSTD1.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > FixCrossSTD1.tStartRefresh + std1_trial_duration-frameTolerance:
                # keep track of stop time/frame for later
                FixCrossSTD1.tStop = t  # not accounting for scr refresh
                FixCrossSTD1.frameNStop = frameN  # exact frame index
                win.timeOnFlip(FixCrossSTD1, 'tStopRefresh')  # time at next scr refresh
                FixCrossSTD1.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
            core.quit()
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in TriadSTD1Components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # -------Ending Routine "TriadSTD1"-------
    for thisComponent in TriadSTD1Components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)

    SoundSTD1.stop()  # ensure sound has stopped at end of routine
    # the Routine "TriadSTD1" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    thisExp.nextEntry()
    
# completed 21.0 repeats of 'STDBlock1'


# set up handler to look after randomisation of conditions etc
LoopBlock1 = data.TrialHandler(nReps=104.0, method='sequential', 
    extraInfo=expInfo, originPath=-1,
    trialList=[None],
    seed=None, name='LoopBlock1')
thisExp.addLoop(LoopBlock1)  # add the loop to the experiment
thisLoopBlock1 = LoopBlock1.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisLoopBlock1.rgb)
if thisLoopBlock1 != None:
    for paramName in thisLoopBlock1:
        exec('{} = thisLoopBlock1[paramName]'.format(paramName))

for thisLoopBlock1 in LoopBlock1:
    currentLoop = LoopBlock1
    # abbreviate parameter names if possible (e.g. rgb = thisLoopBlock1.rgb)
    if thisLoopBlock1 != None:
        for paramName in thisLoopBlock1:
            exec('{} = thisLoopBlock1[paramName]'.format(paramName))
    
    # ------Prepare to start Routine "Block1"-------
    continueRoutine = True
    # update component parameters for each repeat
    b1_trial_duration = b1_duration_lists.pop()
    
    thisExp.addData('b1_trial_duration', b1_trial_duration)
    thisExp.addData('b1_sequence', b1_sequences[LoopBlock1.thisN])
    
    
    SoundB1.setSound(b1_sequences[LoopBlock1.thisN], secs=1.26, hamming=True)
    SoundB1.setVolume(1.0, log=False)
    # keep track of which components have finished
    Block1Components = [SoundB1, FixCrossB1]
    for thisComponent in Block1Components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    Block1Clock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
    frameN = -1
    
    # -------Run Routine "Block1"-------
    while continueRoutine:
        # get current time
        t = Block1Clock.getTime()
        tThisFlip = win.getFutureFlipTime(clock=Block1Clock)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # start/stop SoundB1
        if SoundB1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            SoundB1.frameNStart = frameN  # exact frame index
            SoundB1.tStart = t  # local t and not account for scr refresh
            SoundB1.tStartRefresh = tThisFlipGlobal  # on global time
            now = ptb.GetSecs()
            SoundB1.play(when=now+0.5)  # sync with win flip

            # send triggers
            if b1_sequences[LoopBlock1.thisN] == 'std_xxxxY.wav':
                #port.setData(11)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR11',label='TR11')
            if b1_sequences[LoopBlock1.thisN] == 'dev_xxxxY.wav':
                #port.setData(12)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR12',label='TR12')
            if b1_sequences[LoopBlock1.thisN] == 'omi.wav':
                #port.setData(13)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR13',label='TR13')

        if SoundB1.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > SoundB1.tStartRefresh + 1.26 + 0.5 -frameTolerance:
                # keep track of stop time/frame for later
                SoundB1.tStop = t  # not accounting for scr refresh
                SoundB1.frameNStop = frameN  # exact frame index
                win.timeOnFlip(SoundB1, 'tStopRefresh')  # time at next scr refresh
                SoundB1.stop()
        
        # *FixCrossB1* updates
        if FixCrossB1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            FixCrossB1.frameNStart = frameN  # exact frame index
            FixCrossB1.tStart = t  # local t and not account for scr refresh
            FixCrossB1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(FixCrossB1, 'tStartRefresh')  # time at next scr refresh
            FixCrossB1.setAutoDraw(True)
        if FixCrossB1.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > FixCrossB1.tStartRefresh + b1_trial_duration-frameTolerance:
                # keep track of stop time/frame for later
                FixCrossB1.tStop = t  # not accounting for scr refresh
                FixCrossB1.frameNStop = frameN  # exact frame index
                win.timeOnFlip(FixCrossB1, 'tStopRefresh')  # time at next scr refresh
                FixCrossB1.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
            core.quit()
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Block1Components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # -------Ending Routine "Block1"-------
    for thisComponent in Block1Components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    
    SoundB1.stop()  # ensure sound has stopped at end of routine
    # the Routine "Block1" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    thisExp.nextEntry()
    
# completed 104.0 repeats of 'LoopBlock1'

# set up handler to look after randomisation of conditions etc
STDBlock2 = data.TrialHandler(nReps=21.0, method='random', 
    extraInfo=expInfo, originPath=-1,
    trialList=[None],
    seed=None, name='STDBlock2')
thisExp.addLoop(STDBlock2)  # add the loop to the experiment
thisSTDBlock2 = STDBlock2.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisSTDBlock2.rgb)
if thisSTDBlock2 != None:
    for paramName in thisSTDBlock2:
        exec('{} = thisSTDBlock2[paramName]'.format(paramName))

for thisSTDBlock2 in STDBlock2:
    currentLoop = STDBlock2
    # abbreviate parameter names if possible (e.g. rgb = thisSTDBlock2.rgb)
    if thisSTDBlock2 != None:
        for paramName in thisSTDBlock2:
            exec('{} = thisSTDBlock2[paramName]'.format(paramName))
    
    # ------Prepare to start Routine "TrialSTD2"-------
    continueRoutine = True
    # update component parameters for each repeat
    std2_trial_duration = std2_duration_lists.pop()
    
    thisExp.addData('std2_trial_duration', std2_trial_duration)
    
    SoundSTD2.setSound(std2_sequences[STDBlock2.thisN], secs=1.26, hamming=True)
    SoundSTD2.setVolume(1.0, log=False)
    # keep track of which components have finished
    TrialSTD2Components = [SoundSTD2, FixCrossSTD2]
    for thisComponent in TrialSTD2Components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    TrialSTD2Clock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
    frameN = -1
    
    # -------Run Routine "TrialSTD2"-------
    while continueRoutine:
        # get current time
        t = TrialSTD2Clock.getTime()
        tThisFlip = win.getFutureFlipTime(clock=TrialSTD2Clock)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)

        # start/stop SoundSTD2
        if SoundSTD2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            SoundSTD2.frameNStart = frameN  # exact frame index
            SoundSTD2.tStart = t  # local t and not account for scr refresh
            SoundSTD2.tStartRefresh = tThisFlipGlobal  # on global time
            now = ptb.GetSecs()
            SoundSTD2.play(when=now+0.5)  # sync with win flip
            #port.setData(11)
            #win.callOnFlip(port.setData,0)
            win.callOnFlip(eci_client.send_event, event_type='TR11',label='TR11')  # Send the trigger, synced to the screen refresh

        if SoundSTD2.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > SoundSTD2.tStartRefresh + 1.26 + 0.5 -frameTolerance:
                # keep track of stop time/frame for later
                SoundSTD2.tStop = t  # not accounting for scr refresh
                SoundSTD2.frameNStop = frameN  # exact frame index
                win.timeOnFlip(SoundSTD2, 'tStopRefresh')  # time at next scr refresh
                SoundSTD2.stop()
        
        # *FixCrossSTD2* updates
        if FixCrossSTD2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            FixCrossSTD2.frameNStart = frameN  # exact frame index
            FixCrossSTD2.tStart = t  # local t and not account for scr refresh
            FixCrossSTD2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(FixCrossSTD2, 'tStartRefresh')  # time at next scr refresh
            FixCrossSTD2.setAutoDraw(True)
        if FixCrossSTD2.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > FixCrossSTD2.tStartRefresh + std2_trial_duration-frameTolerance:
                # keep track of stop time/frame for later
                FixCrossSTD2.tStop = t  # not accounting for scr refresh
                FixCrossSTD2.frameNStop = frameN  # exact frame index
                win.timeOnFlip(FixCrossSTD2, 'tStopRefresh')  # time at next scr refresh
                FixCrossSTD2.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
            core.quit()
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in TrialSTD2Components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # -------Ending Routine "TrialSTD2"-------
    for thisComponent in TrialSTD2Components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    
    SoundSTD2.stop()  # ensure sound has stopped at end of routine
    # the Routine "TrialSTD2" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    thisExp.nextEntry()
    
# completed 21.0 repeats of 'STDBlock2'


# set up handler to look after randomisation of conditions etc
LoopBlock2 = data.TrialHandler(nReps=104.0, method='sequential', 
    extraInfo=expInfo, originPath=-1,
    trialList=[None],
    seed=None, name='LoopBlock2')
thisExp.addLoop(LoopBlock2)  # add the loop to the experiment
thisLoopBlock2 = LoopBlock2.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisLoopBlock2.rgb)
if thisLoopBlock2 != None:
    for paramName in thisLoopBlock2:
        exec('{} = thisLoopBlock2[paramName]'.format(paramName))

for thisLoopBlock2 in LoopBlock2:
    currentLoop = LoopBlock2
    # abbreviate parameter names if possible (e.g. rgb = thisLoopBlock2.rgb)
    if thisLoopBlock2 != None:
        for paramName in thisLoopBlock2:
            exec('{} = thisLoopBlock2[paramName]'.format(paramName))
    
    # ------Prepare to start Routine "Block2"-------
    continueRoutine = True
    # update component parameters for each repeat
    b2_trial_duration = b2_duration_lists.pop()
    thisExp.addData('b2_trial_duration', b2_trial_duration)
    
    thisExp.addData('b2_sequence', b2_sequences[LoopBlock2.thisN])
    
    
    SoundB2.setSound(b2_sequences[LoopBlock2.thisN], secs=1.26, hamming=True)
    SoundB2.setVolume(1.0, log=False)
    # keep track of which components have finished
    Block2Components = [SoundB2, FixCrossB2]
    for thisComponent in Block2Components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    Block2Clock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
    frameN = -1
    
    # -------Run Routine "Block2"-------
    while continueRoutine:
        # get current time
        t = Block2Clock.getTime()
        tThisFlip = win.getFutureFlipTime(clock=Block2Clock)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # start/stop SoundB2
        if SoundB2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            SoundB2.frameNStart = frameN  # exact frame index
            SoundB2.tStart = t  # local t and not account for scr refresh
            SoundB2.tStartRefresh = tThisFlipGlobal  # on global time
            now = ptb.GetSecs()
            SoundB2.play(when=now+0.5)  # sync with win flip

            # send triggers
            if b2_sequences[LoopBlock2.thisN] == 'std_xxxxY.wav':
                #port.setData(11)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR11',label='TR11')
            if b2_sequences[LoopBlock2.thisN] == 'dev_xxxxY.wav':
                #port.setData(12)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR12',label='TR12')
            if b2_sequences[LoopBlock2.thisN] == 'omi.wav':
                #port.setData(13)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR13',label='TR13')
                
        if SoundB2.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > SoundB2.tStartRefresh + 1.26 + 0.5 -frameTolerance:
                # keep track of stop time/frame for later
                SoundB2.tStop = t  # not accounting for scr refresh
                SoundB2.frameNStop = frameN  # exact frame index
                win.timeOnFlip(SoundB2, 'tStopRefresh')  # time at next scr refresh
                SoundB2.stop()
        
        # *FixCrossB2* updates
        if FixCrossB2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            FixCrossB2.frameNStart = frameN  # exact frame index
            FixCrossB2.tStart = t  # local t and not account for scr refresh
            FixCrossB2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(FixCrossB2, 'tStartRefresh')  # time at next scr refresh
            FixCrossB2.setAutoDraw(True)
        if FixCrossB2.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > FixCrossB2.tStartRefresh + b2_trial_duration-frameTolerance:
                # keep track of stop time/frame for later
                FixCrossB2.tStop = t  # not accounting for scr refresh
                FixCrossB2.frameNStop = frameN  # exact frame index
                win.timeOnFlip(FixCrossB2, 'tStopRefresh')  # time at next scr refresh
                FixCrossB2.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
            core.quit()
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Block2Components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # -------Ending Routine "Block2"-------
    for thisComponent in Block2Components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)

    SoundB2.stop()  # ensure sound has stopped at end of routine
    # the Routine "Block2" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    thisExp.nextEntry()
    
# completed 104.0 repeats of 'LoopBlock2'


# ------Prepare to start Routine "TrialRest"-------
continueRoutine = True
# update component parameters for each repeat
Start_2.keys = []
Start_2.rt = []
_Start_2_allKeys = []
# keep track of which components have finished
TrialRestComponents = [TextRest, Start_2]
for thisComponent in TrialRestComponents:
    thisComponent.tStart = None
    thisComponent.tStop = None
    thisComponent.tStartRefresh = None
    thisComponent.tStopRefresh = None
    if hasattr(thisComponent, 'status'):
        thisComponent.status = NOT_STARTED
# reset timers
t = 0
_timeToFirstFrame = win.getFutureFlipTime(clock="now")
TrialRestClock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
frameN = -1

# -------Run Routine "TrialRest"-------
while continueRoutine:
    # get current time
    t = TrialRestClock.getTime()
    tThisFlip = win.getFutureFlipTime(clock=TrialRestClock)
    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
    # update/draw components on each frame
    
    # *TextRest* updates
    if TextRest.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
        # keep track of start time/frame for later
        TextRest.frameNStart = frameN  # exact frame index
        TextRest.tStart = t  # local t and not account for scr refresh
        TextRest.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(TextRest, 'tStartRefresh')  # time at next scr refresh
        TextRest.setAutoDraw(True)
    
    # *Start_2* updates
    waitOnFlip = False
    if Start_2.status == NOT_STARTED and tThisFlip >= 0.5-frameTolerance:
        # keep track of start time/frame for later
        Start_2.frameNStart = frameN  # exact frame index
        Start_2.tStart = t  # local t and not account for scr refresh
        Start_2.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(Start_2, 'tStartRefresh')  # time at next scr refresh
        Start_2.status = STARTED
        # keyboard checking is just starting
        waitOnFlip = True
        win.callOnFlip(Start_2.clock.reset)  # t=0 on next screen flip
        win.callOnFlip(Start_2.clearEvents, eventType='keyboard')  # clear events on next screen flip
    if Start_2.status == STARTED and not waitOnFlip:
        theseKeys = Start_2.getKeys(keyList=['space'], waitRelease=False)
        _Start_2_allKeys.extend(theseKeys)
        if len(_Start_2_allKeys):
            Start_2.keys = _Start_2_allKeys[-1].name  # just the last key pressed
            Start_2.rt = _Start_2_allKeys[-1].rt
            # a response ends the routine
            continueRoutine = False
    
    # check for quit (typically the Esc key)
    if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
        core.quit()
    
    # check if all components have finished
    if not continueRoutine:  # a component has requested a forced-end of Routine
        break
    continueRoutine = False  # will revert to True if at least one component still running
    for thisComponent in TrialRestComponents:
        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
            continueRoutine = True
            break  # at least one component has not yet finished
    
    # refresh the screen
    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
        win.flip()

# -------Ending Routine "TrialRest"-------
for thisComponent in TrialRestComponents:
    if hasattr(thisComponent, "setAutoDraw"):
        thisComponent.setAutoDraw(False)

# the Routine "TrialRest" was not non-slip safe, so reset the non-slip timer
routineTimer.reset()

# set up handler to look after randomisation of conditions etc
STDBlock3 = data.TrialHandler(nReps=21.0, method='random', 
    extraInfo=expInfo, originPath=-1,
    trialList=[None],
    seed=None, name='STDBlock3')
thisExp.addLoop(STDBlock3)  # add the loop to the experiment
thisSTDBlock3 = STDBlock3.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisSTDBlock3.rgb)
if thisSTDBlock3 != None:
    for paramName in thisSTDBlock3:
        exec('{} = thisSTDBlock3[paramName]'.format(paramName))

for thisSTDBlock3 in STDBlock3:
    currentLoop = STDBlock3
    # abbreviate parameter names if possible (e.g. rgb = thisSTDBlock3.rgb)
    if thisSTDBlock3 != None:
        for paramName in thisSTDBlock3:
            exec('{} = thisSTDBlock3[paramName]'.format(paramName))
    
    # ------Prepare to start Routine "TrialSTD3"-------
    continueRoutine = True
    # update component parameters for each repeat
    std3_trial_duration = std3_duration_lists.pop()
    
    thisExp.addData('std3_trial_duration', std3_trial_duration)
    
    
    SoundSTD3.setSound(std3_sequences[STDBlock3.thisN], secs=1.26, hamming=True)
    SoundSTD3.setVolume(1.0, log=False)
    # keep track of which components have finished
    TrialSTD3Components = [SoundSTD3, FixCrossSTD3]
    for thisComponent in TrialSTD3Components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    TrialSTD3Clock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
    frameN = -1
    
    # -------Run Routine "TrialSTD3"-------
    while continueRoutine:
        # get current time
        t = TrialSTD3Clock.getTime()
        tThisFlip = win.getFutureFlipTime(clock=TrialSTD3Clock)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # start/stop SoundSTD3
        if SoundSTD3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            SoundSTD3.frameNStart = frameN  # exact frame index
            SoundSTD3.tStart = t  # local t and not account for scr refresh
            SoundSTD3.tStartRefresh = tThisFlipGlobal  # on global time
            now = ptb.GetSecs()
            SoundSTD3.play(when=now+0.5)  # sync with win flip
            #port.setData(11)
            #win.callOnFlip(port.setData,0)
            win.callOnFlip(eci_client.send_event, event_type='TR11',label='TR11') # Send the trigger, synced to the screen refresh
            
        if SoundSTD3.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > SoundSTD3.tStartRefresh + 1.26 + 0.5 -frameTolerance:
                # keep track of stop time/frame for later
                SoundSTD3.tStop = t  # not accounting for scr refresh
                SoundSTD3.frameNStop = frameN  # exact frame index
                win.timeOnFlip(SoundSTD3, 'tStopRefresh')  # time at next scr refresh
                SoundSTD3.stop()
        
        # *FixCrossSTD3* updates
        if FixCrossSTD3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            FixCrossSTD3.frameNStart = frameN  # exact frame index
            FixCrossSTD3.tStart = t  # local t and not account for scr refresh
            FixCrossSTD3.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(FixCrossSTD3, 'tStartRefresh')  # time at next scr refresh
            FixCrossSTD3.setAutoDraw(True)
        if FixCrossSTD3.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > FixCrossSTD3.tStartRefresh + std3_trial_duration-frameTolerance:
                # keep track of stop time/frame for later
                FixCrossSTD3.tStop = t  # not accounting for scr refresh
                FixCrossSTD3.frameNStop = frameN  # exact frame index
                win.timeOnFlip(FixCrossSTD3, 'tStopRefresh')  # time at next scr refresh
                FixCrossSTD3.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
            core.quit()
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in TrialSTD3Components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # -------Ending Routine "TrialSTD3"-------
    for thisComponent in TrialSTD3Components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    
    SoundSTD3.stop()  # ensure sound has stopped at end of routine
    # the Routine "TrialSTD3" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    thisExp.nextEntry()
    
# completed 21.0 repeats of 'STDBlock3'


# set up handler to look after randomisation of conditions etc
LoopBlock3 = data.TrialHandler(nReps=104.0, method='sequential', 
    extraInfo=expInfo, originPath=-1,
    trialList=[None],
    seed=None, name='LoopBlock3')
thisExp.addLoop(LoopBlock3)  # add the loop to the experiment
thisLoopBlock3 = LoopBlock3.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisLoopBlock3.rgb)
if thisLoopBlock3 != None:
    for paramName in thisLoopBlock3:
        exec('{} = thisLoopBlock3[paramName]'.format(paramName))

for thisLoopBlock3 in LoopBlock3:
    currentLoop = LoopBlock3
    # abbreviate parameter names if possible (e.g. rgb = thisLoopBlock3.rgb)
    if thisLoopBlock3 != None:
        for paramName in thisLoopBlock3:
            exec('{} = thisLoopBlock3[paramName]'.format(paramName))
    
    # ------Prepare to start Routine "Block3"-------
    continueRoutine = True
    # update component parameters for each repeat
    b3_trial_duration = b3_duration_lists.pop()
    thisExp.addData('b3_trial_duration', b3_trial_duration)
    
    thisExp.addData('b3_sequence', b3_sequences[LoopBlock3.thisN])
    
    SoundB3.setSound(b3_sequences[LoopBlock3.thisN], secs=1.26, hamming=True)
    SoundB3.setVolume(1.0, log=False)
    # keep track of which components have finished
    Block3Components = [SoundB3, FixCrossB3]
    for thisComponent in Block3Components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    Block3Clock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
    frameN = -1
    
    # -------Run Routine "Block3"-------
    while continueRoutine:
        # get current time
        t = Block3Clock.getTime()
        tThisFlip = win.getFutureFlipTime(clock=Block3Clock)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # start/stop SoundB3
        if SoundB3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            SoundB3.frameNStart = frameN  # exact frame index
            SoundB3.tStart = t  # local t and not account for scr refresh
            SoundB3.tStartRefresh = tThisFlipGlobal  # on global time
            now = ptb.GetSecs()
            SoundB3.play(when=now+0.5)  # sync with win flip

            # send triggers
            if b3_sequences[LoopBlock3.thisN] == 'std_xxxxY.wav':
                #port.setData(11)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR11',label='TR11')
            if b3_sequences[LoopBlock3.thisN] == 'dev_xxxxY.wav':
                #port.setData(12)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR12',label='TR12')
            if b3_sequences[LoopBlock3.thisN] == 'omi.wav':
                #port.setData(13)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR13',label='TR13')
        if SoundB3.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > SoundB3.tStartRefresh + 1.26 + 0.5 -frameTolerance:
                # keep track of stop time/frame for later
                SoundB3.tStop = t  # not accounting for scr refresh
                SoundB3.frameNStop = frameN  # exact frame index
                win.timeOnFlip(SoundB3, 'tStopRefresh')  # time at next scr refresh
                SoundB3.stop()
        
        # *FixCrossB3* updates
        if FixCrossB3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            FixCrossB3.frameNStart = frameN  # exact frame index
            FixCrossB3.tStart = t  # local t and not account for scr refresh
            FixCrossB3.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(FixCrossB3, 'tStartRefresh')  # time at next scr refresh
            FixCrossB3.setAutoDraw(True)
        if FixCrossB3.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > FixCrossB3.tStartRefresh + b3_trial_duration-frameTolerance:
                # keep track of stop time/frame for later
                FixCrossB3.tStop = t  # not accounting for scr refresh
                FixCrossB3.frameNStop = frameN  # exact frame index
                win.timeOnFlip(FixCrossB3, 'tStopRefresh')  # time at next scr refresh
                FixCrossB3.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
            core.quit()
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Block3Components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # -------Ending Routine "Block3"-------
    for thisComponent in Block3Components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    
    SoundB3.stop()  # ensure sound has stopped at end of routine
    # the Routine "Block3" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    thisExp.nextEntry()
    
# completed 104.0 repeats of 'LoopBlock3'

# set up handler to look after randomisation of conditions etc
STDBlock4 = data.TrialHandler(nReps=21.0, method='random', 
    extraInfo=expInfo, originPath=-1,
    trialList=[None],
    seed=None, name='STDBlock4')
thisExp.addLoop(STDBlock4)  # add the loop to the experiment
thisSTDBlock4 = STDBlock4.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisSTDBlock4.rgb)
if thisSTDBlock4 != None:
    for paramName in thisSTDBlock4:
        exec('{} = thisSTDBlock4[paramName]'.format(paramName))

for thisSTDBlock4 in STDBlock4:
    currentLoop = STDBlock4
    # abbreviate parameter names if possible (e.g. rgb = thisSTDBlock4.rgb)
    if thisSTDBlock4 != None:
        for paramName in thisSTDBlock4:
            exec('{} = thisSTDBlock4[paramName]'.format(paramName))
    
    # ------Prepare to start Routine "TrialSTD4"-------
    continueRoutine = True
    # update component parameters for each repeat
    std4_trial_duration = std4_duration_lists.pop()
    
    thisExp.addData('std4_trial_duration', std4_trial_duration)
    
    
    SoundSTD4.setSound(std4_sequences[STDBlock4.thisN], secs=1.26, hamming=True)
    SoundSTD4.setVolume(1.0, log=False)
    # keep track of which components have finished
    TrialSTD4Components = [SoundSTD4, FixCrossSTD4]
    for thisComponent in TrialSTD4Components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    TrialSTD4Clock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
    frameN = -1
    
    # -------Run Routine "TrialSTD4"-------
    while continueRoutine:
        # get current time
        t = TrialSTD4Clock.getTime()
        tThisFlip = win.getFutureFlipTime(clock=TrialSTD4Clock)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # start/stop SoundSTD4
        if SoundSTD4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            SoundSTD4.frameNStart = frameN  # exact frame index
            SoundSTD4.tStart = t  # local t and not account for scr refresh
            SoundSTD4.tStartRefresh = tThisFlipGlobal  # on global time
            now = ptb.GetSecs()
            SoundSTD4.play(when=now+0.5)  # sync with win flip
            #port.setData(11)
            #win.callOnFlip(port.setData,0)
            win.callOnFlip(eci_client.send_event, event_type='TR11',label='TR11') # Send the trigger, synced to the screen refresh

        if SoundSTD4.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > SoundSTD4.tStartRefresh + 1.26 + 0.5 -frameTolerance:
                # keep track of stop time/frame for later
                SoundSTD4.tStop = t  # not accounting for scr refresh
                SoundSTD4.frameNStop = frameN  # exact frame index
                win.timeOnFlip(SoundSTD4, 'tStopRefresh')  # time at next scr refresh
                SoundSTD4.stop()
        
        # *FixCrossSTD4* updates
        if FixCrossSTD4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            FixCrossSTD4.frameNStart = frameN  # exact frame index
            FixCrossSTD4.tStart = t  # local t and not account for scr refresh
            FixCrossSTD4.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(FixCrossSTD4, 'tStartRefresh')  # time at next scr refresh
            FixCrossSTD4.setAutoDraw(True)
        if FixCrossSTD4.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > FixCrossSTD4.tStartRefresh + std4_trial_duration-frameTolerance:
                # keep track of stop time/frame for later
                FixCrossSTD4.tStop = t  # not accounting for scr refresh
                FixCrossSTD4.frameNStop = frameN  # exact frame index
                win.timeOnFlip(FixCrossSTD4, 'tStopRefresh')  # time at next scr refresh
                FixCrossSTD4.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
            core.quit()
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in TrialSTD4Components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # -------Ending Routine "TrialSTD4"-------
    for thisComponent in TrialSTD4Components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    
    SoundSTD4.stop()  # ensure sound has stopped at end of routine
    # the Routine "TrialSTD4" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    thisExp.nextEntry()
    
# completed 21.0 repeats of 'STDBlock4'


# set up handler to look after randomisation of conditions etc
LoopBlock4 = data.TrialHandler(nReps=104.0, method='sequential', 
    extraInfo=expInfo, originPath=-1,
    trialList=[None],
    seed=None, name='LoopBlock4')
thisExp.addLoop(LoopBlock4)  # add the loop to the experiment
thisLoopBlock4 = LoopBlock4.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisLoopBlock4.rgb)
if thisLoopBlock4 != None:
    for paramName in thisLoopBlock4:
        exec('{} = thisLoopBlock4[paramName]'.format(paramName))

for thisLoopBlock4 in LoopBlock4:
    currentLoop = LoopBlock4
    # abbreviate parameter names if possible (e.g. rgb = thisLoopBlock4.rgb)
    if thisLoopBlock4 != None:
        for paramName in thisLoopBlock4:
            exec('{} = thisLoopBlock4[paramName]'.format(paramName))
    
    # ------Prepare to start Routine "Block4"-------
    continueRoutine = True
    # update component parameters for each repeat
    b4_trial_duration = b4_duration_lists.pop()
    thisExp.addData('b4_trial_duration', b4_trial_duration)
    
    thisExp.addData('b4_sequence', b4_sequences[LoopBlock4.thisN])
    
    SoundB4.setSound(b4_sequences[LoopBlock4.thisN], secs=1.26, hamming=True)
    SoundB4.setVolume(1.0, log=False)
    # keep track of which components have finished
    Block4Components = [SoundB4, FixCrossB4]
    for thisComponent in Block4Components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    Block4Clock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
    frameN = -1
    
    # -------Run Routine "Block4"-------
    while continueRoutine:
        # get current time
        t = Block4Clock.getTime()
        tThisFlip = win.getFutureFlipTime(clock=Block4Clock)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # start/stop SoundB4
        if SoundB4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            SoundB4.frameNStart = frameN  # exact frame index
            SoundB4.tStart = t  # local t and not account for scr refresh
            SoundB4.tStartRefresh = tThisFlipGlobal  # on global time
            now = ptb.GetSecs()
            SoundB4.play(when=now+0.5)  # sync with win flip

            # send triggers
            if b4_sequences[LoopBlock4.thisN] == 'std_xxxxY.wav':
                #port.setData(11)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR11',label='TR11')
            if b4_sequences[LoopBlock4.thisN] == 'dev_xxxxY.wav':
                #port.setData(12)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR12',label='TR12')
            if b4_sequences[LoopBlock4.thisN] == 'omi.wav':
                #port.setData(13)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR13',label='TR13')
                            
        if SoundB4.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > SoundB4.tStartRefresh + 1.26 + 0.5 -frameTolerance:
                # keep track of stop time/frame for later
                SoundB4.tStop = t  # not accounting for scr refresh
                SoundB4.frameNStop = frameN  # exact frame index
                win.timeOnFlip(SoundB4, 'tStopRefresh')  # time at next scr refresh
                SoundB4.stop()
        
        # *FixCrossB4* updates
        if FixCrossB4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            FixCrossB4.frameNStart = frameN  # exact frame index
            FixCrossB4.tStart = t  # local t and not account for scr refresh
            FixCrossB4.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(FixCrossB4, 'tStartRefresh')  # time at next scr refresh
            FixCrossB4.setAutoDraw(True)
        if FixCrossB4.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > FixCrossB4.tStartRefresh + b4_trial_duration-frameTolerance:
                # keep track of stop time/frame for later
                FixCrossB4.tStop = t  # not accounting for scr refresh
                FixCrossB4.frameNStop = frameN  # exact frame index
                win.timeOnFlip(FixCrossB4, 'tStopRefresh')  # time at next scr refresh
                FixCrossB4.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
            core.quit()
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Block4Components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # -------Ending Routine "Block4"-------
    for thisComponent in Block4Components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    
    SoundB4.stop()  # ensure sound has stopped at end of routine
    # the Routine "Block4" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    thisExp.nextEntry()
    
# completed 104.0 repeats of 'LoopBlock4'


# ------Prepare to start Routine "TrialRest"-------
continueRoutine = True
# update component parameters for each repeat
Start_2.keys = []
Start_2.rt = []
_Start_2_allKeys = []
# keep track of which components have finished
TrialRestComponents = [TextRest, Start_2]
for thisComponent in TrialRestComponents:
    thisComponent.tStart = None
    thisComponent.tStop = None
    thisComponent.tStartRefresh = None
    thisComponent.tStopRefresh = None
    if hasattr(thisComponent, 'status'):
        thisComponent.status = NOT_STARTED
# reset timers
t = 0
_timeToFirstFrame = win.getFutureFlipTime(clock="now")
TrialRestClock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
frameN = -1

# -------Run Routine "TrialRest"-------
while continueRoutine:
    # get current time
    t = TrialRestClock.getTime()
    tThisFlip = win.getFutureFlipTime(clock=TrialRestClock)
    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
    # update/draw components on each frame
    
    # *TextRest* updates
    if TextRest.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
        # keep track of start time/frame for later
        TextRest.frameNStart = frameN  # exact frame index
        TextRest.tStart = t  # local t and not account for scr refresh
        TextRest.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(TextRest, 'tStartRefresh')  # time at next scr refresh
        TextRest.setAutoDraw(True)
    
    # *Start_2* updates
    waitOnFlip = False
    if Start_2.status == NOT_STARTED and tThisFlip >= 0.5-frameTolerance:
        # keep track of start time/frame for later
        Start_2.frameNStart = frameN  # exact frame index
        Start_2.tStart = t  # local t and not account for scr refresh
        Start_2.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(Start_2, 'tStartRefresh')  # time at next scr refresh
        Start_2.status = STARTED
        # keyboard checking is just starting
        waitOnFlip = True
        win.callOnFlip(Start_2.clock.reset)  # t=0 on next screen flip
        win.callOnFlip(Start_2.clearEvents, eventType='keyboard')  # clear events on next screen flip
    if Start_2.status == STARTED and not waitOnFlip:
        theseKeys = Start_2.getKeys(keyList=['space'], waitRelease=False)
        _Start_2_allKeys.extend(theseKeys)
        if len(_Start_2_allKeys):
            Start_2.keys = _Start_2_allKeys[-1].name  # just the last key pressed
            Start_2.rt = _Start_2_allKeys[-1].rt
            # a response ends the routine
            continueRoutine = False
    
    # check for quit (typically the Esc key)
    if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
        core.quit()
    
    # check if all components have finished
    if not continueRoutine:  # a component has requested a forced-end of Routine
        break
    continueRoutine = False  # will revert to True if at least one component still running
    for thisComponent in TrialRestComponents:
        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
            continueRoutine = True
            break  # at least one component has not yet finished
    
    # refresh the screen
    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
        win.flip()

# -------Ending Routine "TrialRest"-------
for thisComponent in TrialRestComponents:
    if hasattr(thisComponent, "setAutoDraw"):
        thisComponent.setAutoDraw(False)

# the Routine "TrialRest" was not non-slip safe, so reset the non-slip timer
routineTimer.reset()

# set up handler to look after randomisation of conditions etc
STDBlock5 = data.TrialHandler(nReps=21.0, method='random', 
    extraInfo=expInfo, originPath=-1,
    trialList=[None],
    seed=None, name='STDBlock5')
thisExp.addLoop(STDBlock5)  # add the loop to the experiment
thisSTDBlock5 = STDBlock5.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisSTDBlock5.rgb)
if thisSTDBlock5 != None:
    for paramName in thisSTDBlock5:
        exec('{} = thisSTDBlock5[paramName]'.format(paramName))

for thisSTDBlock5 in STDBlock5:
    currentLoop = STDBlock5
    # abbreviate parameter names if possible (e.g. rgb = thisSTDBlock5.rgb)
    if thisSTDBlock5 != None:
        for paramName in thisSTDBlock5:
            exec('{} = thisSTDBlock5[paramName]'.format(paramName))
    
    # ------Prepare to start Routine "TrialSTD5"-------
    continueRoutine = True
    # update component parameters for each repeat
    std5_trial_duration = std5_duration_lists.pop()
    
    thisExp.addData('std5_trial_duration', std5_trial_duration)
    
    
    SoundSTD5.setSound(std5_sequences[STDBlock5.thisN], secs=1.26, hamming=True)
    SoundSTD5.setVolume(1.0, log=False)
    # keep track of which components have finished
    TrialSTD5Components = [SoundSTD5, FixCrossSTD5]
    for thisComponent in TrialSTD5Components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    TrialSTD5Clock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
    frameN = -1
    
    # -------Run Routine "TrialSTD5"-------
    while continueRoutine:
        # get current time
        t = TrialSTD5Clock.getTime()
        tThisFlip = win.getFutureFlipTime(clock=TrialSTD5Clock)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # start/stop SoundSTD5
        if SoundSTD5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            SoundSTD5.frameNStart = frameN  # exact frame index
            SoundSTD5.tStart = t  # local t and not account for scr refresh
            SoundSTD5.tStartRefresh = tThisFlipGlobal  # on global time
            now = ptb.GetSecs()
            SoundSTD5.play(when=now+0.5)  # sync with win flip
            #port.setData(11)
            #win.callOnFlip(port.setData,0)
            win.callOnFlip(eci_client.send_event, event_type='TR11',label='TR11') # Send the trigger, synced to the screen refresh

        if SoundSTD5.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > SoundSTD5.tStartRefresh + 1.26 + 0.5 -frameTolerance:
                # keep track of stop time/frame for later
                SoundSTD5.tStop = t  # not accounting for scr refresh
                SoundSTD5.frameNStop = frameN  # exact frame index
                win.timeOnFlip(SoundSTD5, 'tStopRefresh')  # time at next scr refresh
                SoundSTD5.stop()
        
        # *FixCrossSTD5* updates
        if FixCrossSTD5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            FixCrossSTD5.frameNStart = frameN  # exact frame index
            FixCrossSTD5.tStart = t  # local t and not account for scr refresh
            FixCrossSTD5.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(FixCrossSTD5, 'tStartRefresh')  # time at next scr refresh
            FixCrossSTD5.setAutoDraw(True)
        if FixCrossSTD5.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > FixCrossSTD5.tStartRefresh + std5_trial_duration-frameTolerance:
                # keep track of stop time/frame for later
                FixCrossSTD5.tStop = t  # not accounting for scr refresh
                FixCrossSTD5.frameNStop = frameN  # exact frame index
                win.timeOnFlip(FixCrossSTD5, 'tStopRefresh')  # time at next scr refresh
                FixCrossSTD5.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
            core.quit()
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in TrialSTD5Components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # -------Ending Routine "TrialSTD5"-------
    for thisComponent in TrialSTD5Components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    
    SoundSTD5.stop()  # ensure sound has stopped at end of routine
    # the Routine "TrialSTD5" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    thisExp.nextEntry()
    
# completed 21.0 repeats of 'STDBlock5'


# set up handler to look after randomisation of conditions etc
LoopBlock5 = data.TrialHandler(nReps=104.0, method='sequential', 
    extraInfo=expInfo, originPath=-1,
    trialList=[None],
    seed=None, name='LoopBlock5')
thisExp.addLoop(LoopBlock5)  # add the loop to the experiment
thisLoopBlock5 = LoopBlock5.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisLoopBlock5.rgb)
if thisLoopBlock5 != None:
    for paramName in thisLoopBlock5:
        exec('{} = thisLoopBlock5[paramName]'.format(paramName))

for thisLoopBlock5 in LoopBlock5:
    currentLoop = LoopBlock5
    # abbreviate parameter names if possible (e.g. rgb = thisLoopBlock5.rgb)
    if thisLoopBlock5 != None:
        for paramName in thisLoopBlock5:
            exec('{} = thisLoopBlock5[paramName]'.format(paramName))
    
    # ------Prepare to start Routine "Block5"-------
    continueRoutine = True
    # update component parameters for each repeat
    b5_trial_duration = b5_duration_lists.pop()
    thisExp.addData('b5_trial_duration', b5_trial_duration)
    
    thisExp.addData('b5_sequence', b5_sequences[LoopBlock5.thisN])
    
    
    SoundB5.setSound(b5_sequences[LoopBlock5.thisN], secs=1.26, hamming=True)
    SoundB5.setVolume(1.0, log=False)
    # keep track of which components have finished
    Block5Components = [SoundB5, FixCrossB5]
    for thisComponent in Block5Components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    Block5Clock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
    frameN = -1
    
    # -------Run Routine "Block5"-------
    while continueRoutine:
        # get current time
        t = Block5Clock.getTime()
        tThisFlip = win.getFutureFlipTime(clock=Block5Clock)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # start/stop SoundB5
        if SoundB5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            SoundB5.frameNStart = frameN  # exact frame index
            SoundB5.tStart = t  # local t and not account for scr refresh
            SoundB5.tStartRefresh = tThisFlipGlobal  # on global time
            now = ptb.GetSecs()
            SoundB5.play(when=now + 0.5)  # sync with win flip

            # send triggers
            if b5_sequences[LoopBlock5.thisN] == 'std_xxxxY.wav':
                #port.setData(11)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR11',label='TR11')
            if b5_sequences[LoopBlock5.thisN] == 'dev_xxxxY.wav':
                #port.setData(12)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR12',label='TR12')
            if b5_sequences[LoopBlock5.thisN] == 'omi.wav':
                #port.setData(13)
                #win.callOnFlip(port.setData, 0)
                win.callOnFlip(eci_client.send_event, event_type='TR13',label='TR13')
                
        if SoundB5.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > SoundB5.tStartRefresh + 1.26 + 0.5 -frameTolerance:
                # keep track of stop time/frame for later
                SoundB5.tStop = t  # not accounting for scr refresh
                SoundB5.frameNStop = frameN  # exact frame index
                win.timeOnFlip(SoundB5, 'tStopRefresh')  # time at next scr refresh
                SoundB5.stop()
        
        # *FixCrossB5* updates
        if FixCrossB5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            FixCrossB5.frameNStart = frameN  # exact frame index
            FixCrossB5.tStart = t  # local t and not account for scr refresh
            FixCrossB5.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(FixCrossB5, 'tStartRefresh')  # time at next scr refresh
            FixCrossB5.setAutoDraw(True)
        if FixCrossB5.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > FixCrossB5.tStartRefresh + b5_trial_duration-frameTolerance:
                # keep track of stop time/frame for later
                FixCrossB5.tStop = t  # not accounting for scr refresh
                FixCrossB5.frameNStop = frameN  # exact frame index
                win.timeOnFlip(FixCrossB5, 'tStopRefresh')  # time at next scr refresh
                FixCrossB5.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
            core.quit()
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in Block5Components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # -------Ending Routine "Block5"-------
    for thisComponent in Block5Components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    
    SoundB5.stop()  # ensure sound has stopped at end of routine
    # the Routine "Block5" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    thisExp.nextEntry()
    
# completed 104.0 repeats of 'LoopBlock5'

# ------Prepare to start Routine "Finished"-------
continueRoutine = True
# update component parameters for each repeat
Finishspace.keys = []
Finishspace.rt = []
_Finishspace_allKeys = []
# keep track of which components have finished
FinishedComponents = [Finish, Finishspace]
for thisComponent in FinishedComponents:
    thisComponent.tStart = None
    thisComponent.tStop = None
    thisComponent.tStartRefresh = None
    thisComponent.tStopRefresh = None
    if hasattr(thisComponent, 'status'):
        thisComponent.status = NOT_STARTED
# reset timers
t = 0
_timeToFirstFrame = win.getFutureFlipTime(clock="now")
FinishedClock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
frameN = -1

# -------Run Routine "Finished"-------
while continueRoutine:
    # get current time
    t = FinishedClock.getTime()
    tThisFlip = win.getFutureFlipTime(clock=FinishedClock)
    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
    # update/draw components on each frame
    
    # *Finish* updates
    if Finish.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
        # keep track of start time/frame for later
        Finish.frameNStart = frameN  # exact frame index
        Finish.tStart = t  # local t and not account for scr refresh
        Finish.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(Finish, 'tStartRefresh')  # time at next scr refresh
        Finish.setAutoDraw(True)
    
    # *Finishspace* updates
    waitOnFlip = False
    if Finishspace.status == NOT_STARTED and tThisFlip >= 0.5-frameTolerance:
        # keep track of start time/frame for later
        Finishspace.frameNStart = frameN  # exact frame index
        Finishspace.tStart = t  # local t and not account for scr refresh
        Finishspace.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(Finishspace, 'tStartRefresh')  # time at next scr refresh
        Finishspace.status = STARTED
        # keyboard checking is just starting
        waitOnFlip = True
        win.callOnFlip(Finishspace.clock.reset)  # t=0 on next screen flip
        win.callOnFlip(Finishspace.clearEvents, eventType='keyboard')  # clear events on next screen flip
    if Finishspace.status == STARTED and not waitOnFlip:
        theseKeys = Finishspace.getKeys(keyList=['space'], waitRelease=False)
        _Finishspace_allKeys.extend(theseKeys)
        if len(_Finishspace_allKeys):
            Finishspace.keys = _Finishspace_allKeys[-1].name  # just the last key pressed
            Finishspace.rt = _Finishspace_allKeys[-1].rt
            # a response ends the routine
            continueRoutine = False
    
    # check for quit (typically the Esc key)
    if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
        core.quit()
    
    # check if all components have finished
    if not continueRoutine:  # a component has requested a forced-end of Routine
        break
    continueRoutine = False  # will revert to True if at least one component still running
    for thisComponent in FinishedComponents:
        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
            continueRoutine = True
            break  # at least one component has not yet finished
    
    # refresh the screen
    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
        win.flip()

# -------Ending Routine "Finished"-------
for thisComponent in FinishedComponents:
    if hasattr(thisComponent, "setAutoDraw"):
        thisComponent.setAutoDraw(False)
# the Routine "Finished" was not non-slip safe, so reset the non-slip timer
routineTimer.reset()

# stop communication with NetStation
eci_client.end_rec()
eci_client.disconnect()

# Flip one final time so any remaining win.callOnFlip() 
# and win.timeOnFlip() tasks get executed before quitting
win.flip()

# these shouldn't be strictly necessary (should auto-save)
thisExp.saveAsWideText(filename+'.csv', delim='auto')
thisExp.saveAsPickle(filename)
logging.flush()
# make sure everything is closed down
thisExp.abort()  # or data files will save again on exit
win.close()
core.quit()
