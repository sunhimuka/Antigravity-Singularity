import time
import logging
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import os
from threading import Thread

logger = logging.getLogger("Ouroboros")

class OuroborosHandler(FileSystemEventHandler):
    def __init__(self, callback):
        self.callback = callback

    def on_created(self, event):
        if not event.is_directory:
            logger.info(f"New tool detected: {event.src_path}")
            self.callback(event.src_path)

    def on_modified(self, event):
        if not event.is_directory:
            logger.info(f"Tool update detected: {event.src_path}")
            self.callback(event.src_path)

class OuroborosWatcher:
    """
    Monitors the tool directory for new capabilities and triggers hot-loading.
    """
    def __init__(self, watch_path: str, on_new_tool_callback):
        self.watch_path = watch_path
        self.callback = on_new_tool_callback
        self.observer = Observer()

    def start(self):
        if not os.path.exists(self.watch_path):
            os.makedirs(self.watch_path)
            
        event_handler = OuroborosHandler(self.callback)
        self.observer.schedule(event_handler, self.watch_path, recursive=False)
        self.observer.start()
        logger.info(f"Ouroboros is watching: {self.watch_path}")

    def stop(self):
        self.observer.stop()
        self.observer.join()
        logger.info("Ouroboros watcher stopped.")
