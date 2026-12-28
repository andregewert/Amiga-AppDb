/* AppMenu.rexx - example for the ARexx port of AppDb
 *
 * Shows the programs of a category and starts the one that is chosen:
 *
 *   rx AppMenu.rexx [category]
 *
 * The categories are those of the desktop files: Utility, Game, Graphics, ...
 *
 * Copyright (c) 2026 André Gewert, MIT License
 */
/* not called CATEGORY or COUNT: these names stand for parts of the stem below */
PARSE ARG wanted
wanted = STRIP(wanted)
IF wanted = '' THEN wanted = 'Utility'

IF ~SHOW('P', 'APPDB') THEN DO
   SAY 'AppDb is not running.'
   EXIT 10
END
ADDRESS APPDB
LIST apps.

found = 0
DO i = 0 TO apps.COUNT - 1
   IF UPPER(apps.i.CATEGORY) = UPPER(wanted) THEN DO
      found = found + 1
      ids.found = apps.i.ID
      SAY RIGHT(found, 3) apps.i.NAME
   END
END
IF found = 0 THEN DO
   SAY 'There is no program in the category' wanted
   EXIT 5
END

SAY 'Number of the program to start, or return:'
PARSE PULL number
IF DATATYPE(number, 'W') THEN
   IF number >= 1 & number <= found THEN DO
      number = number + 0
      LAUNCH ids.number
   END
