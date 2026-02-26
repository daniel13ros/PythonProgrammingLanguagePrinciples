# Written by Daniel Rosman 211765565


def parking(cost_per_hour, reg_spots, prio_spots, vip_spots):
    """
    Create an immutable parking ADT that manages three parking types.
    Raises and prints an error for invalid price or parking places.
    Parameters:
      cost_per_hour – base hourly rate
      reg_spots, prio_spots, vip_spots – number of spots for Regular, Priority, VIP
    Returns a dispatch function implemented with match–case.
    """
    if cost_per_hour < 0:
        print("the price value is bad")
        raise ValueError("the price value is bad")
    if reg_spots < 1 or prio_spots < 1 or vip_spots < 1:
        print("parking places error")
        raise IndexError("parking places error")

    spots = {'Regular': reg_spots, 'Priority': prio_spots, 'VIP': vip_spots}
    multipliers = {'Regular': 1, 'Priority': 2, 'VIP': 3}
    vehicles = []  # list of [car_no, parking_type, hours_parked]

    def dispatch(msg, *args):
        """
        dispatch(msg, *args) – handles ADT operations:
          'start_parking', 'next_time', 'print_list', 'print_parking', 'end_parking'
        Raises and prints an error for invalid car_no or ptype.
        """
        match msg:
            case 'start_parking':
                try:
                    car_no, ptype = args
                except ValueError:
                    print("start_parking requires car_no and parking_type")
                    raise ValueError("start_parking args error")
                if isinstance(car_no, str):
                    print("incorrect car number")
                    raise ValueError("incorrect type number")
                if ptype not in spots:
                    print(f"{ptype} is incorrect parking type")
                    raise TypeError(ptype + " is incorrect parking type")
                # ensure same car isn't parked twice
                if any(v[0] == car_no for v in vehicles):
                    print("vehicle already parked")
                    return
                # count used spots of this type
                used = sum(1 for v in vehicles if v[1] == ptype)
                if used >= spots[ptype]:
                    print(f"{ptype} parking is full")
                    return
                # start with 1 hour parked
                vehicles.append([car_no, ptype, 1])

            case 'next_time':
                # increment parking time for all vehicles
                for v in vehicles:
                    v[2] += 1

            case 'print_list':
                # return an iterator-like dict with 'next' and 'end'
                idx = [0]

                def nxt():
                    if idx[0] < len(vehicles):
                        car_no, ptype, hours = vehicles[idx[0]]
                        print(f"car: {car_no}, parking type: {ptype}, parking time: {hours}")
                        idx[0] += 1
                    else:
                        print("no car")

                return {'next': nxt}

            case 'print_parking':
                # args: ptype
                ptype = args[0]
                # print only vehicles of given type
                for car_no, t, hours in vehicles:
                    if t == ptype:
                        print(f"car: {car_no}, parking time: {hours}")

            case 'end_parking':
                # args: car_no
                car_no = args[0]
                for i, (num, ptype, hours) in enumerate(vehicles):
                    if num == car_no:
                        # print summary and compute fee
                        print(f"car: {num}, parking type: {ptype}, parking time: {hours}")
                        fee = hours * cost_per_hour * multipliers[ptype]
                        print(f"payment: {fee}")
                        # free up a spot and remove vehicle
                        spots[ptype] += 1
                        vehicles.pop(i)
                        return
                print("car not found")

            case _:
                # unrecognized command
                print("unknown command")

    return dispatch


if __name__ == '__main__':
    try:
        park1 = parking(-10, 3, 3, 3)
    except Exception:
        pass
    try:
        park1 = parking(10, 0, 3, 3)
    except Exception:
        pass

    park1 = parking(10, 3, 3, 3)
    try:
        park1('start_parking', 'aaa', 'VIP')
    except Exception:
        pass

    try:
        park1('start_parking', 223, 'VIP1')
    except Exception:
        pass

    park1('start_parking', 222, 'Regular')
    park1('start_parking', 223, 'Regular')
    park1('next_time')
    park1('start_parking', 224, 'Regular')
    park1('start_parking', 225, 'VIP')
    prn = park1('print_list')
    print(prn)
    for _ in range(6):
        prn['next']()
