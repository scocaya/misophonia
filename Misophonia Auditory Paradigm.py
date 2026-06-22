from psychopy import sound, visual, core, gui
from psychopy.hardware import keyboard
import random
import csv
import psychtoolbox as ptb

from egi_pynetstation.NetStation import NetStation

# Can you see this code? Why not?
# =====================================================
# PARTICIPANT INFO
# =====================================================

expInfo = {
    "participant": ""
}

dlg = gui.DlgFromDict(
    expInfo,
    title="Auditory Oddball"
)

if not dlg.OK:
    core.quit()



# =====================================================
# NETSTATION CONNECTION
# =====================================================

IP_ns = "10.10.10.42"
IP_amp = "10.10.10.51"
port_ns = 55513


eci_client = NetStation(
    IP_ns,
    port_ns
)

eci_client.connect(
    ntp_ip=IP_amp
)

eci_client.begin_rec()


eci_client.send_event(
    event_type="STRT",
    label="STRT"
)



# =====================================================
# WINDOW
# =====================================================

win = visual.Window(
    size=(1024,768),
    fullscr=True,
    color="black",
    units="height"
)


fix = visual.TextStim(
    win,
    text="+",
    color="white",
    height=0.1
)


instructions = visual.TextStim(
    win,
    text=
    "Listen carefully.\n\n"
    "Press 1 for LOW tone.\n"
    "Press 2 for HIGH tone.\n\n"
    "Press SPACE to start.",
    color="white",
    height=0.05
)



# =====================================================
# CREATE ODDBALL SEQUENCE
# =====================================================

n_trials = 500

trials = []

last = "standard"


for i in range(n_trials):

    if last == "deviant":

        current = "standard"

    else:

        if random.random() < 0.20:
            current = "deviant"

        else:
            current = "standard"


    trials.append(current)

    last = current



print(
    "Standards:",
    trials.count("standard")
)

print(
    "Deviants:",
    trials.count("deviant")
)



# =====================================================
# CREATE TONES
# =====================================================

standard = sound.Sound(
    value=1000,
    secs=0.250,
    sampleRate=44100,
    stereo=True
)


deviant = sound.Sound(
    value=4000,
    secs=0.250,
    sampleRate=44100,
    stereo=True
)


standard.setVolume(1)
deviant.setVolume(1)



# =====================================================
# START
# =====================================================

instructions.draw()
win.flip()


start_keyboard = keyboard.Keyboard()


while True:

    if start_keyboard.getKeys(
        keyList=["space"]
    ):
        break



# =====================================================
# EXPERIMENT LOOP
# =====================================================

response_device = keyboard.Keyboard()

results = []


for trial_num, trial in enumerate(trials):


    # fixation

    fix.draw()
    win.flip()



    # remove old presses

    response_device.clearEvents()



    # check premature presses

    early = response_device.getKeys(
        keyList=["1","2"],
        waitRelease=False
    )


    if len(early):

        eci_client.send_event(
            event_type="EARLY",
            label="EARLY"
        )



    # choose tone

    if trial == "standard":

        stim = standard

        eeg_trigger = "STD1"

        correct_answer = "1"


    else:

        stim = deviant

        eeg_trigger = "DEV4"

        correct_answer = "2"



    # exact onset time

    onset = ptb.GetSecs()


    stim.play(
        when=onset
    )


    # EEG trigger

    eci_client.send_event(
        event_type=eeg_trigger,
        label=eeg_trigger
    )



    # reaction clock

    rt_clock = core.Clock()

    rt_clock.reset()



    response = None

    RT = None



    # response window

    while rt_clock.getTime() < 1.5:


        keys = response_device.getKeys(
            keyList=["1","2"],
            waitRelease=False
        )


        if len(keys):

            response = keys[0].name

            RT = keys[0].rt

            break




    # classify response

    if response == correct_answer:

        accuracy = 1

        response_type = "CORR"


    elif response is None:

        accuracy = 0

        response_type = "MISS"


    else:

        accuracy = 0

        response_type = "INCOR"



    # send response marker

    eci_client.send_event(
        event_type=response_type,
        label=response_type
    )



    # save trial

    results.append({

        "trial": trial_num + 1,

        "stimulus": trial,

        "correct_response": correct_answer,

        "response": response,

        "reaction_time": RT,

        "accuracy": accuracy,

        "response_type": response_type

    })



    # maintain 900 ms SOA

    elapsed = ptb.GetSecs() - onset

    remaining = 0.900 - elapsed


    if remaining > 0:

        core.wait(remaining)




# =====================================================
# SAVE DATA
# =====================================================

filename = (
    "participant_" +
    expInfo["participant"] +
    "_behavior.csv"
)


with open(
    filename,
    "w",
    newline=""
) as f:


    writer = csv.DictWriter(
        f,
        fieldnames=results[0].keys()
    )

    writer.writeheader()

    writer.writerows(results)




# =====================================================
# END EEG
# =====================================================

eci_client.send_event(
    event_type="STOP",
    label="STOP"
)


eci_client.end_rec()

eci_client.disconnect()


win.close()

core.quit()
