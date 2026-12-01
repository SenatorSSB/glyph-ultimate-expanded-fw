#include "comms/RoutedUsbSession.hpp"
#include <atomic>

extern "C" bool tud_mounted();

namespace {
// The TinyUSB device task is the sole mount publisher. Reading its epoch
// distinguishes unmount/remount even if no gameplay call ran between them.
std::atomic<uint32_t> mount_epoch{0};
}

extern "C" void tud_mount_cb() {
    const uint32_t prior = mount_epoch.load(std::memory_order_relaxed);
    if (prior != UINT32_MAX) mount_epoch.store(prior + 1, std::memory_order_release);
}

uint32_t routed_usb_session() {
    const uint32_t epoch = mount_epoch.load(std::memory_order_acquire);
    return epoch != UINT32_MAX && tud_mounted() ? epoch : 0;
}
