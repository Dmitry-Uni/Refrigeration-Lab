# =============================================================================
# Excel Available Columns
    #
    # Elapsed Time
    # Sample Number
    # T1
    # T2
    # T3
    # T4
    # T5
    # T6
    # T7
    # T8
    # T9
    # Refrigerant Flow
    # Pressure P1
    # Pressure P2
    # Water Flow F1
    # Water Flow F2
    # Pump 1 Setting
    # Pump 2 Setting
    # Compressor Setting
    # Compressor Speed
    # Qout
    # Qin
    # Motor Current I
    # Work In W
    # Coefficient of Performance
    # Evaporator Saturation Temperature
    # Condenser Saturation Temperature
    # Evaporator Superheat
    # Condenser Subcooling
    # Saturated Temperature Tin
    # Saturated Temperature Tout
    # Saturated Temperature Tin .1
    # Saturated Temperature Tout .1
    # Mass Flow
    # Volume Flow
    # =============================================================================

    # Example usage:
    #p1 = Plotter("Elapsed Time", "Coefficient of Performance", "Qout", "Qin", secondary_threshold=5.0)
    #p1.plot_data()

from plotting import Plotter

# Core X/Y
x_axis = "Elapsed Time"
y_axis = "Coefficient of Performance"

# Extras
extra_1 = "Qout"
extra_2 = "Qin"

# Plotter instances
p1 = Plotter(x_axis, y_axis, extra_1, extra_2, secondary_threshold=5.0, two_sided_threshold=True)
p1.plot_data()