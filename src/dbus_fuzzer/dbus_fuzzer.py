import asyncio
import json

from dbus_next.aio import MessageBus
from dbus_next.constants import BusType
from dbus_next.message import Message


DEFAULTS = {
    "i" : 0,
    "s" : "hello",
    "b" : True,
}

VALUES = {
    "i": [0, 1, -1, 2147483647, -2147483648],
    "s" : [
        "",
        "hello-1",
        ",,,",
        "tag1,tag2,tag3,tag4,tag5,tag6",
        "$",
        "A" * 1024
    ],
    "b" : [True, False]
}


async def main():


    with open('config.json', 'r') as f:
        config = json.load(f)

    SIGNATURE = config["signature"]
    FUZZ_FIELDS = config["fuzz_fields"]

    bus = await MessageBus(bus_type=BusType.SYSTEM).connect()


    for index, type_char in enumerate(SIGNATURE):
        print(index, type_char)
        if index not in FUZZ_FIELDS:
           continue


        for testvalue in VALUES[type_char]:

            body = [
                DEFAULTS["i"],
                DEFAULTS["s"],
                DEFAULTS["b"],
            ]

            body[index] = testvalue


        # for payload in payloads:
            msg = Message(
                destination=config['destination'],
                path=config['path'],
                interface=config['interface'],
                member=config['member'],
                signature=config['signature'],
                body=body
            )

            reply = await bus.call(msg)


            await asyncio.sleep(2)


if __name__ == "__main__":
    asyncio.run(main())
