# Embedded and hardware developer: methods

## Firmware part
<!-- words: firmware, driver, uart, i2c, spi, прошивк, драйвер, датчик, микроконтроллер -->
Read the datasheet page and errata, quote numbers from there. Check voltage levels, clock, pull-ups. Bring up in steps: power, clock, blink, bus, data. Interrupts are short, waiting has a limit. Verify the bus with a logic analyser before blaming the code.

## Battery life
<!-- words: battery, power, sleep, батаре, энергопотреб, питани, сон -->
Budget: current × time for each state, sum per day, divide the usable capacity (not the printed one). Measure sleep current on the real board, pins and pull-ups included. Usual thieves: radio, LED, regulator, polling. Compare the calculation with a day of measurement.

## Update in the field
<!-- words: update, ota, bootloader, обновлени, загрузчик -->
Two slots or a recovery image, signed image, version check. Switch only after a full download and a check sum; return to the old one if the new one does not report itself healthy. Test loss of power at each stage. Roll out to a few devices first.
