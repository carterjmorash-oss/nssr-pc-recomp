# NSSR Recomp

Static recompilation of *Nintendo Switch Sports Resort* (Nintendo Switch 2) to native Windows.

This project is forked from [DKB Recomp](https://github.com/Lucas-blip-png/dkb-pc-recomp) by Lucas-blip-png and contributors, which is built on TotK Recomp. All credit for the original recompilation runtime, lifter, Horizon host, Vulkan backend, and installer backend goes to those projects and their contributors.

This is an AI-assisted project, like DKB Recomp.

> **Status:** Early development. This is not playable yet and there is no release. The game currently boots past graphics, audio, Mii, font, voice-chat, save-data, and RAM-disk initialization, starts drawing, and stays on the loading screen while working through boot tasks. It has not reached the title screen yet.

## Important

No game files are included, and none ever will be. You will need your own copy of *Nintendo Switch Sports Resort*, dumped from your own console. Instructions for obtaining those files will not be provided.

## Goals

- Retarget the DKB Recomp runtime from *Donkey Kong Bananza* to *Nintendo Switch Sports Resort*
- Boot through the Horizon host to RomFS mount and the first NVN 2 graphics calls
- Render the title screen, then work toward playable sports
- Support Joy-Con 2, original Joy-Con, and DualSense motion controls
- Use a PC mouse or DualSense touchpad for Skateboarding mouse input when Joy-Con 2 is unavailable
- Add graphics, performance, and controller settings after the game runs
- Build an original launcher/setup UI on top of the reused installer backend
- Accept both `.nup` files and ExeFS/RomFS folders in setup
- Add mod support and a GameBanana mod browser to the launcher later

## Roadmap

- [x] Fork DKB Recomp
- [x] Create the `resort` branch
- [x] Add ZBIC NSO decompression support
- [x] Run the lifter with 0 unsupported instructions
- [x] Pack RomFS
- [x] Compile the generated C
- [x] Boot to `nnMain` and RomFS mount
- [x] Reach the first NVN 2 graphics calls
- [x] Open a game window
- [x] Boot past early system services to the loading screen
- [ ] Add the Resort target
- [ ] Render the title screen
- [ ] Add motion-controller mapping and calibration
- [ ] Add graphics, performance, and controller settings
- [ ] Build the launcher/setup UI

## License

This project is licensed under the same license as DKB Recomp. See [LICENSE](LICENSE).
