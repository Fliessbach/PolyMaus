if fileReadable("example.wav") or fileReadable("example.TextGrid") or fileReadable("example_polytonia.TextGrid")
    exitScript: "Use a fresh folder. An example file already exists."
endif
Create Sound from formula: "example", 1, 0, 3, 44100, "0.2*sin(2*pi*150*x)"
Save as WAV file: "example.wav"
To TextGrid: "ORT-MAU KAN-MAU SPK-MAU TRN", ""
for tier to 2
    Insert boundary: tier, 1
    Insert boundary: tier, 2
    Set interval text: tier, 1, "cada"
    Set interval text: tier, 2, "dedo"
    Set interval text: tier, 3, "nada"
endfor
Set interval text: 3, 1, "S1"
Set interval text: 4, 1, "cada dedo nada"
Save as text file: "example.TextGrid"
Create TextGrid: 0, 3, "tone", ""
Set interval text: 1, 1, "H"
Save as text file: "example_polytonia.TextGrid"
