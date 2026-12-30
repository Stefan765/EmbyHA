"""Unit tests verifying state_class configuration on EmbyHA numeric sensors (Issue #69)."""
import unittest
import tests.ha_mock  # Load HA mock environment

from homeassistant.components.sensor import SensorStateClass
from custom_components.embyha.sensor import (
    EmbyHALibrarySensor,
    EmbyHAFavoritesCountSensor,
    EmbyHAUnwatchedCountSensor,
    EmbyHAUnwatchedMoviesSensor,
    EmbyHAUnwatchedSeriesSensor,
    EmbyHAUnwatchedEpisodesSensor,
    EmbyHAWatchedCountSensor,
    EmbyHAWatchedEpisodesSensor,
    EmbyHAWatchedSeriesSensor,
    EmbyHAWatchedMoviesSensor,
    EmbyHAMoviesCountSensor,
    EmbyHASeriesCountSensor,
    EmbyHAEpisodesCountSensor,
    EmbyHAActiveSessionsSensor,
    EmbyHAConnectedClientsSensor,
    EmbyHATranscodingSessionsSensor,
    EmbyHAMediaStorageFreeSensor,
    EmbyHALiveTVChannelsSensor,
    EmbyHAMediaStorageFreePercentSensor,
    EmbyHAMoviesPercentageSensor,
    EmbyHASeriesPercentageSensor,
    EmbyHAEpisodesPercentageSensor,
    EmbyHALibraryStorageSensor,
)


class TestSensorStateClasses(unittest.TestCase):
    """Test that all numeric count, session, percentage, and storage sensors define SensorStateClass.MEASUREMENT."""

    def test_count_sensors_have_measurement_state_class(self):
        """Verify issue #69: count sensors define SensorStateClass.MEASUREMENT so HA charts them as graphs."""
        count_sensor_classes = [
            EmbyHALibrarySensor,
            EmbyHAFavoritesCountSensor,
            EmbyHAUnwatchedCountSensor,
            EmbyHAUnwatchedMoviesSensor,
            EmbyHAUnwatchedSeriesSensor,
            EmbyHAUnwatchedEpisodesSensor,
            EmbyHAWatchedCountSensor,
            EmbyHAWatchedEpisodesSensor,
            EmbyHAWatchedSeriesSensor,
            EmbyHAWatchedMoviesSensor,
            EmbyHAMoviesCountSensor,
            EmbyHASeriesCountSensor,
            EmbyHAEpisodesCountSensor,
            EmbyHAActiveSessionsSensor,
            EmbyHAConnectedClientsSensor,
            EmbyHATranscodingSessionsSensor,
        ]

        for sensor_cls in count_sensor_classes:
            with self.subTest(sensor=sensor_cls.__name__):
                self.assertEqual(
                    getattr(sensor_cls, "_attr_state_class", None),
                    SensorStateClass.MEASUREMENT,
                    f"{sensor_cls.__name__} must define _attr_state_class = SensorStateClass.MEASUREMENT",
                )

    def test_storage_and_percentage_sensors_have_measurement_state_class(self):
        """Verify storage and percentage sensors also define SensorStateClass.MEASUREMENT."""
        measurement_sensor_classes = [
            EmbyHAMediaStorageFreeSensor,
            EmbyHALiveTVChannelsSensor,
            EmbyHAMediaStorageFreePercentSensor,
            EmbyHAMoviesPercentageSensor,
            EmbyHASeriesPercentageSensor,
            EmbyHAEpisodesPercentageSensor,
            EmbyHALibraryStorageSensor,
        ]

        for sensor_cls in measurement_sensor_classes:
            with self.subTest(sensor=sensor_cls.__name__):
                self.assertEqual(
                    getattr(sensor_cls, "_attr_state_class", None),
                    SensorStateClass.MEASUREMENT,
                    f"{sensor_cls.__name__} must define _attr_state_class = SensorStateClass.MEASUREMENT",
                )


if __name__ == "__main__":
    unittest.main()
