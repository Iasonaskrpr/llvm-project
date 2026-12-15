program unsigned_demo
    implicit none

    unsigned(1)  :: u1
    unsigned(2)  :: u2
    unsigned(4)  :: u4
    unsigned(8)  :: u8

    u1   = 200u_1
    u2   = 60000u_2
    u4   = 4000000000u_4
    u8   = 18000000000000000000u_8

    print *, "Done" ! Breakpoint here

end program unsigned_demo
