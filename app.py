import numpy as np
from music21 import converter, instrument, note, chord, stream
import random

print("Loading MIDI file...")

# Load MIDI file
midi = converter.parse("furelise.mid")

notes = []

for element in midi.flat:
    if isinstance(element, note.Note):
        notes.append(str(element.pitch))
    elif isinstance(element, chord.Chord):
        notes.append('.'.join(str(n) for n in element.normalOrder))

print("Total notes extracted:", len(notes))


generated_notes = []

for i in range(50):
    generated_notes.append(random.choice(notes))

print("Generated Notes:")
print(generated_notes)

output_notes = []

for pattern in generated_notes:

    if '.' in pattern:
        notes_in_chord = pattern.split('.')
        chord_notes = []

        for current_note in notes_in_chord:
            new_note = note.Note(int(current_note))
            new_note.storedInstrument = instrument.Piano()
            chord_notes.append(new_note)

        new_chord = chord.Chord(chord_notes)
        output_notes.append(new_chord)

    else:
        new_note = note.Note(pattern)
        new_note.storedInstrument = instrument.Piano()
        output_notes.append(new_note)

midi_stream = stream.Stream(output_notes)
midi_stream.write('midi', fp='generated_music.mid')

print("Generated MIDI saved as generated_music.mid")
