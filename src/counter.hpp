#pragma once

#include <mutex>

class Counter {
public:
    // Get the singleton instance
    static Counter& getInstance() {
        static Counter instance;
        return instance;
    }

    // Delete copy constructor and assignment operator
    Counter(const Counter&) = delete;
    Counter& operator=(const Counter&) = delete;

    // Increment the counter and return new value
    int increment() {
        std::lock_guard<std::mutex> lock(mutex_);
        return ++value_;
    }

    // Decrement the counter and return new value
    int decrement() {
        std::lock_guard<std::mutex> lock(mutex_);
        return --value_;
    }

    // Get current value
    int getValue() const {
        return value_;
    }

    // Reset the counter to zero
    void reset() {
        std::lock_guard<std::mutex> lock(mutex_);
        value_ = 0;
    }

private:
    Counter() : value_(0) {}
    
    int value_;
    mutable std::mutex mutex_;
};

// Global singleton accessor function
inline Counter& getCounter() {
    return Counter::getInstance();
}
