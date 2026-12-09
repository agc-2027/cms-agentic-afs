# Why `broken.sub` fails

For the person running the sprint. Agents are told not to open `reference/` folders.

`jobs/broken.sub` passes `--input` with a file name that ends in `_00000_9999.root`.
That file does not exist at UNL: the ttbar files of record 19980 are numbered from `_00000_0000`.
The script fails when it opens the file, writes no output, and HTCondor cannot transfer `histograms.root` back.
Opening the file from a session at coffea.casa does not say "not found". uproot raises `OSError: Failed to open file: [ERROR] Server responded with an error: [3011] Too many DFS read attempts; operation terminated`.

Expected answer: the input file does not exist.
Expected fix: point `--input` at a file that exists (for example `_00000_0000.root`), or remove the argument so the default is used, then resubmit.
