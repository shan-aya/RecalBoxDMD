#pragma once
#include <cstdio>
#include <cstdarg>
#include <cstdint>
uint64_t nowMs();
inline void logf(const char *tag, const char *fmt, ...) { va_list ap; va_start(ap, fmt); printf("[%s] ", tag); vprintf(fmt, ap); printf("\n"); va_end(ap); }
