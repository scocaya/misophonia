#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2021.2.3),
    on March 15, 2022, at 11:26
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

from psychopy import parallel #import serial
port = parallel.ParallelPort(address=0x3FB8)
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
expName = 'PE_omi_std'  # from the Builder filename that created this script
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
    originPath='E:\\Psychopy_USB\\PE_omi_std.py',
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
    text="Welcome!\n\nThis session consists of one block. \n\nIn this block, you are required to pay attention to sound stimuli. \n\nPlease always keep your eyes fixed on the cross during the test.\n\nIf you're ready, please press the 'space' key to start.",
    font='Open Sans',
    pos=(0, 0), height=0.04, wrapWidth=None, ori=0.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=0.0);
Start = keyboard.Keyboard()

# Initialize components for Routine "Block"
BlockClock = core.Clock()
import random

# define the sound sequence
b_sequences = ['omi.wav']*125

# define a random list of time range Fixation cross duration 
b_lists = random.sample(range(1300, 1500), 125)

# get the list of fixation cross duration
b_temlists = []
for b_list in b_lists:
    b_temlists.append(b_list / 1000 + 1.26)
b_duration_lists = b_temlists

Sound = sound.Sound('A', secs=1.26, sampleRate=44100, stereo=True, hamming=True,
    name='Sound')
Sound.setVolume(1.0)
FixCross = visual.ShapeStim(
    win=win, name='FixCross', vertices='cross',
    size=(0.05, 0.05),
    ori=0.0, pos=(0, 0),
    lineWidth=0.5,     colorSpace='rgb',  lineColor='white', fillColor='white',
    opacity=None, depth=-2.0, interpolate=True)

# Initialize components for Routine "Finished"
FinishedClock = core.Clock()
Finish = visual.TextStim(win=win, name='Finish',
    text='Great! You have finished this session!\n\nThank You very much for your participation. \n\nPlease wait for the instructor.',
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
LoopBlock = data.TrialHandler(nReps=125.0, method='random', 
    extraInfo=expInfo, originPath=-1,
    trialList=[None],
    seed=None, name='LoopBlock')
thisExp.addLoop(LoopBlock)  # add the loop to the experiment
thisLoopBlock = LoopBlock.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisLoopBlock.rgb)
if thisLoopBlock != None:
    for paramName in thisLoopBlock:
        exec('{} = thisLoopBlock[paramName]'.format(paramName))

for thisLoopBlock in LoopBlock:
    currentLoop = LoopBlock
    # abbreviate parameter names if possible (e.g. rgb = thisLoopBlock.rgb)
    if thisLoopBlock != None:
        for paramName in thisLoopBlock:
            exec('{} = thisLoopBlock[paramName]'.format(paramName))
    
    # ------Prepare to start Routine "Block"-------
    continueRoutine = True
    # update component parameters for each repeat
    b_trial_duration = b_duration_lists.pop()
    thisExp.addData('b_trial_duration', b_trial_duration)
    
    
    Sound.setSound(b_sequences[LoopBlock.thisN], secs=1.26, hamming=True)
    Sound.setVolume(1.0, log=False)
    # keep track of which components have finished
    BlockComponents = [Sound, FixCross]
    for thisComponent in BlockComponents:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    BlockClock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
    frameN = -1
    
    # -------Run Routine "Block"-------
    while continueRoutine:
        # get current time
        t = BlockClock.getTime()
        tThisFlip = win.getFutureFlipTime(clock=BlockClock)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # start/stop Sound
        if Sound.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            Sound.frameNStart = frameN  # exact frame index
            Sound.tStart = t  # local t and not account for scr refresh
            Sound.tStartRefresh = tThisFlipGlobal  # on global time
            now = ptb.GetSecs()
            Sound.play(when=now+0.5)  # sync with win flip
            #port.setData(4)
            #win.callOnFlip(port.setData,0)
            win.callOnFlip(eci_client.send_event, event_type='TRG4',label='TRG4')  # Send the trigger, synced to the screen refresh
            

        if Sound.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > Sound.tStartRefresh + 1.26 + 0.5 -frameTolerance:
                # keep track of stop time/frame for later
                Sound.tStop = t  # not accounting for scr refresh
                Sound.frameNStop = frameN  # exact frame index
                win.timeOnFlip(Sound, 'tStopRefresh')  # time at next scr refresh
                Sound.stop()
        
        # *FixCross* updates
        if FixCross.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            FixCross.frameNStart = frameN  # exact frame index
            FixCross.tStart = t  # local t and not account for scr refresh
            FixCross.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(FixCross, 'tStartRefresh')  # time at next scr refresh
            FixCross.setAutoDraw(True)
        if FixCross.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > FixCross.tStartRefresh + b_trial_duration-frameTolerance:
                # keep track of stop time/frame for later
                FixCross.tStop = t  # not accounting for scr refresh
                FixCross.frameNStop = frameN  # exact frame index
                win.timeOnFlip(FixCross, 'tStopRefresh')  # time at next scr refresh
                FixCross.setAutoDraw(False)
        
        # check for quit (typically the Esc key)
        if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
            core.quit()
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in BlockComponents:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # -------Ending Routine "Block"-------
    for thisComponent in BlockComponents:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)

    
    Sound.stop()  # ensure sound has stopped at end of routine
    LoopBlock.addData('Sound.started', Sound.tStartRefresh)
    LoopBlock.addData('Sound.stopped', Sound.tStopRefresh)
    # the Routine "Block" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    thisExp.nextEntry()
    
# completed 125.0 repeats of 'LoopBlock'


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
