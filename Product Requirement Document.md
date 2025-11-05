# Introduction

This Product Requirement Document (PRD) outlines the features, functionalities, and specifications for the development of TrashKeeper.

![alt text](image.png)

## Overview

TrashKeeper is an electronics project and software to help people know when their trash can is full, missing a trash bag, or missing the inside removable bin.

## Core Features

The system will determine:

1. there is a bag in the removable bin
2. the removable bin is missing
3. the bag is getting full and report percentage

## Notification

When there is an anomoly such as the bag being full, missing, or the internal bin is missing, the system will send an appropriate text message.

## Design Considerations

- We don't want spam from the system. Consider a minimum time between alerts (1/hr, 1/day, etc)
- Consider what time of day they go out so we don't wake people up.
- Consider a user interface that can be used to make changes such as garbage days, bin size, alert phone number, etc.

## Stretch Goals

An LED or other display to show percentage
A speaker which tells the user when the bin or bag is missing
Remind users when it is garbage day so they remember to take out the trash
Build a phone app that can be used to manage configuration
