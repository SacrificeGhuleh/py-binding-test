#include <pybind11/pybind11.h>
#include "counter.hpp"

namespace py = pybind11;

PYBIND11_MODULE(counter_lib, m) {
    m.doc() = "A simple counter library with a singleton pattern";

    py::class_<Counter>(m, "Counter")
        .def("increment", &Counter::increment, "Increment the counter and return new value")
        .def("decrement", &Counter::decrement, "Decrement the counter and return new value")
        .def("get_value", &Counter::getValue, "Get the current counter value")
        .def("reset", &Counter::reset, "Reset the counter to zero");

    // Expose the global singleton accessor
    m.def("get_counter", &getCounter, py::return_value_policy::reference,
          "Get the global singleton counter instance");
}
