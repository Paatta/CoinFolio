from app import db


class WatchlistDAO:

    @staticmethod
    def get_watchlist(user):
        return user.watchlist

    @staticmethod
    def is_in_watchlist(user, crypto):
        return crypto in user.watchlist

    @staticmethod
    def add(user, crypto):
        user.watchlist.append(crypto)
        db.session.commit()

    @staticmethod
    def remove(user, crypto):
        if crypto in user.watchlist:
            user.watchlist.remove(crypto)
        db.session.commit()