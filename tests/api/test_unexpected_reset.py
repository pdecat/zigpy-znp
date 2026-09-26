import asyncio

import zigpy_znp.commands as c
from zigpy_znp.exceptions import UnexpectedReset
import zigpy_znp.types as t


def reset_ind():
    return c.SYS.ResetInd.Callback(
        Reason=t.ResetReason.Watchdog,
        TransportRev=2,
        ProductId=1,
        MajorRel=2,
        MinorRel=7,
        MaintRel=1,
    )


async def test_unexpected_reset_is_a_lost_connection(connected_znp, mocker):
    znp, znp_server = connected_znp

    app = mocker.Mock()
    znp.set_application(app)

    # The coordinator reboots on its own: nobody asked, nobody is listening
    znp_server.send(reset_ind())
    await asyncio.sleep(0.01)

    app.connection_lost.assert_called_once()
    (exc,) = app.connection_lost.call_args.args
    assert isinstance(exc, UnexpectedReset)


async def test_requested_reset_is_not_a_lost_connection(connected_znp, mocker):
    znp, znp_server = connected_znp

    app = mocker.Mock()
    znp.set_application(app)

    znp_server.reply_once_to(
        c.SYS.ResetReq.Req(Type=t.ResetType.Soft), responses=[reset_ind()]
    )
    await znp.reset()
    await asyncio.sleep(0.01)

    app.connection_lost.assert_not_called()


async def test_unexpected_reset_without_application(connected_znp, mocker):
    znp, znp_server = connected_znp
    connection_lost = mocker.spy(znp, "connection_lost")

    znp_server.send(reset_ind())
    await asyncio.sleep(0.01)

    connection_lost.assert_not_called()
