#pragma once

// Transport double for the production GamecubeBackend. The separate GameCube
// selector liveness suite exercises the real Joybus decoder against finite PIO.
#include <cstdint>
#include "gamecube_definitions.h"
using uint = unsigned;
using PIO = void *;
constexpr PIO pio0 = nullptr;
#define __no_inline_not_in_flash_func(name) name
struct FakeRP2040 { void idleOtherCore() {} void resumeOtherCore() {} };
inline FakeRP2040 rp2040;

enum class PollStartStatus { IDLE, CONTINUE, POLL };
enum class PollStatus { RUMBLE_OFF, ERROR };
inline PollStartStatus next_poll = PollStartStatus::POLL;
inline PollStatus next_tail = PollStatus::RUMBLE_OFF;
inline gc_report_t receiver{};
inline unsigned report_count = 0;
class GamecubeConsole {
  public:
    GamecubeConsole(uint, PIO, int, int) {}
    PollStartStatus WaitForPollStartBounded(uint32_t (*)()) { return next_poll; }
    PollStatus WaitForPollEnd() { return next_tail; }
    void ResetAfterInvalidPoll() {}
    void SendReport(gc_report_t *report) { receiver = *report; ++report_count; }
    int GetOffset() const { return 0; }
    bool IsIdleAdmitted() const { return next_poll == PollStartStatus::IDLE; }
};
