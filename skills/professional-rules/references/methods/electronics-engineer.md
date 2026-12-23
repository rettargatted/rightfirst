# Electronics engineer: methods

## Circuit
<!-- words: circuit, schematic, design, схем, плат, спроектир, питани -->
Requirements in numbers: voltages, currents, accuracy, temperature. Blocks, then power budget. Components by data sheet limits with spare (voltage of capacitors, power of resistors). Protection of inputs, decoupling by each chip. Simulate the critical. Check availability and a substitute.

## Board layout
<!-- words: pcb, layout, trace, gerber, плат, разводк, трассир, дорожк, гербер, развед, печатн -->
Connectors and hot parts first, then short loops of power and fast signals. Unbroken ground under them. Trace width by current, distance by voltage. Rules of the maker before the start. Test points, marks, holes. Rule check, print at 1:1, second person before ordering.

## Search for a fault
<!-- words: debug, fault, not working, measure, не работает, отлад, неисправн, греется, измер -->
Look and smell, short circuit with power off, then supply with a current limit. Voltages, clock, reset, signals, from the input to the output. Halve the circuit. Compare with a good one. Change one thing. Mains and large capacitors: isolate, discharge, only with training.
