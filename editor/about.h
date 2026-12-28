/**
 * @file about.h
 * @brief The window "About": icon, name, version, copyright.
 *
 * Looks like the About window of TinyDev and Kickdown.
 */
#ifndef ABOUT_H
#define ABOUT_H

#include <exec/types.h>
#include <intuition/classusr.h>
#include <intuition/intuition.h>

/**
 * @brief Show the window and wait until it is closed.
 * @param parent The window object of the main window, which is busy meanwhile.
 * @param parent_win Its window.
 * @param version The version to show.
 */
void about_show(Object *parent, struct Window *parent_win, const char *version);

#endif
