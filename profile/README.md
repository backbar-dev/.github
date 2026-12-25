# Backbar

Backbar helps small organisations build web apps and run them on their own server.

## Where to start

| What you want to do | Where to begin |
| --- | --- |
| Build a web app | Start with [Gas](https://github.com/backbar-dev/gas). It gives you a working Go app with SQLite, htmx and Alpine. |
| Publish a handbook or website | Use [Block](https://github.com/backbar-dev/block) to turn Markdown pages into a static site. |
| Use an app written in another language | Describe its needs in [`backbar.yaml`](https://github.com/backbar-dev/machine/blob/main/spec/backbar-yaml/v1/README.md) and [check the file locally](https://github.com/backbar-dev/cli/blob/main/README.md#check-an-app-declaration-offline). |
| Run a third-party container | Follow the [existing image guide](https://github.com/backbar-dev/machine/blob/main/docs/adding-an-existing-image.md) to identify what the app needs to store. |
| Set up a server | [Theatre’s setup guide](https://github.com/backbar-dev/theatre/blob/main/SETTING-UP.md) covers a new order or a fresh Ubuntu server you already rent. |

The [engineering handbook](https://github.com/backbar-dev/engineering) explains how to work on each project. You can also [build the Induction CLI](https://github.com/backbar-dev/cli/blob/main/README.md#getting-started) and run `backbar guide` in your project folder.

## Explore an example

[South Bay Sailing Club](https://github.com/backbar-dev/southbay-site) is a fictional club with a website built from Block. Its [Requests app](https://github.com/backbar-dev/requests) lets members report a problem and follow the conversation. [Bookings](https://github.com/backbar-dev/bookings) is still in development. There is no booking service to try yet.

## How the projects fit together

- [Label](https://github.com/backbar-dev/label) supplies page templates and styles. [Circuit](https://github.com/backbar-dev/circuit) provides the Go code shared by Gas apps.
- [Machine](https://github.com/backbar-dev/machine) sets up and maintains the server. [Interlock](https://github.com/backbar-dev/interlock) handles sign-in and access.
- [Monitor](https://github.com/backbar-dev/monitor) displays readings from the [collector](https://github.com/backbar-dev/monitor-collector). [Uptime](https://github.com/backbar-dev/uptime) checks public pages from outside the server.

You can also browse the [Build Journal](https://github.com/backbar-dev/build-journal), the [Backbar website](https://github.com/backbar-dev/website) and the [Theatre List prototype](https://github.com/backbar-dev/theatre-list).
